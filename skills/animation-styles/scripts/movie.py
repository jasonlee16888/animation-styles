"""Encode local shots and assemble clips with optional user-supplied narration and subtitles."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def ffmpeg():
    path=shutil.which('ffmpeg')
    if not path: raise ValueError("Install FFmpeg with the libx264 encoder before rendering.")
    return [path,'-hide_banner','-loglevel','error','-nostdin','-n']


def new_path(out):
    path=Path(out)
    if path.suffix.lower()!='.mp4': raise ValueError("Choose a new .mp4 path")
    if os.path.lexists(path): raise FileExistsError(f"Already exists: {path}")
    path.parent.mkdir(parents=True,exist_ok=True)
    return path.absolute()


def dimensions(width,ratio):
    if type(width) is not int or width%2 or not 96<=width<=7680: raise ValueError("Use an even width from 96 to 7680")
    x,y=map(int,ratio.split(':'))
    if not (0<x<=999 and 0<y<=999): raise ValueError('Use a positive aspect ratio')
    height=2*round(width*y/x/2)
    if not 2<=height<=7680 or height*width>34000000: raise ValueError("Reduce output dimensions")
    return width,height


def encode(data,out,width=960,fps=24,crf=17):
    from story import validate
    from stagecraft import frames
    validate(data)
    path=new_path(out)
    width,height=dimensions(width,data.get('ratio','16:9'))
    if not 1<=fps<=120 or not 0<=crf<=51: raise ValueError("Invalid fps or crf")
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        dest=Path(tmp)/'movie.mp4'
        cmd=ffmpeg()+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{width}x{height}','-framerate',str(fps),
            '-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709',
            '-color_trc','bt709','-threads','2','-c:v','libx264','-pix_fmt','yuv420p','-crf',str(crf),'-movflags','+faststart',str(dest)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for image in frames(data,width,height,fps): proc.stdin.write(image)
        if proc.returncode: raise ValueError("FFmpeg render failed")
        os.link(dest,path)
    return path


def probe(path):
    path=Path(path)
    if not path.is_file(): raise ValueError(f"Missing input: {path}")
    if not shutil.which('ffprobe'): raise ValueError("Install ffprobe for video inspection")
    cmd=['ffprobe','-v','error','-of','json','-show_entries',
         'stream=codec_type,codec_name,width,height,nb_frames,duration,avg_frame_rate:format=duration',
         '-protocol_whitelist','file,pipe',str(path.absolute())]
    data=json.loads(subprocess.check_output(cmd,stderr=subprocess.PIPE))
    return data


def stamp(ms):
    h,ms=divmod(ms,3600000)
    m,ms=divmod(ms,60000)
    s,ms=divmod(ms,1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def captions(data,path):
    elapsed=0.
    rows=[]
    items=data.get('subtitles')
    if items is None:
        items=[]
        for shot in data['shots']:
            start=elapsed
            elapsed+=shot['seconds']
            label=shot.get('caption') or shot.get('narration')
            if label: items.append([start,elapsed,label])
    total=sum(s['seconds'] for s in data['shots'])
    if not isinstance(items,list): raise ValueError('subtitles must be an array')
    previous=0
    for item in items:
        if not isinstance(item,(list,tuple)) or len(item)!=3:
            raise ValueError('Each subtitle needs [start, end, text]')
        a,b,label=item
        if type(a) not in (int,float) or type(b) not in (int,float) or not 0<=a<b<=total+.0005 or not isinstance(label,str):
            raise ValueError('Invalid subtitle text or time range')
        start,end=round(a*1000),round(b*1000)
        if start<previous or start>=end: raise ValueError('Subtitle time ranges must be ordered and non-overlapping')
        previous=end
        text='\n'.join(s for s in label.strip().splitlines() if s.strip())
        if text: rows.append(f'{len(rows)+1}\n{stamp(start)} --> {stamp(end)}\n{text}\n\n')
    if not rows: raise ValueError("Add caption or narration text to at least one shot.")
    with Path(path).open('x',encoding='utf-8') as f: f.write(''.join(rows).rstrip()+'\n')


def assemble(clips,out,*,audio=None,srt=None,burn=False,width=960,ratio='16:9',fps=24,film_data=None,keep_audio=False,subtitle_font=None):
    """Normalize dimensions and timebases together. A new soundtrack replaces all original sound."""
    if keep_audio and audio: raise ValueError('Choose --audio or --keep-audio')
    path=new_path(out)
    if not 1<=len(clips)<=120 or not 1<=fps<=120: raise ValueError("Use 1 to 120 clips and 1 to 120 fps")
    spans=None
    if film_data is not None:
        from timeline import frame_spans
        from direction import film
        rows=film(film_data)
        if len(clips)!=len(rows): raise ValueError("Pass one clip per shot, in story order")
        ratio=rows[0]['ratio']
        spans=frame_spans(film_data,fps)
    if subtitle_font and not burn: raise ValueError('Use --subtitle-font with --burn')
    if burn and not srt: raise ValueError("Use --srt with --burn")
    w,h=dimensions(width,ratio)
    cmd=ffmpeg()
    filters=[]
    total=0
    for j,clip in enumerate(clips):
        info=probe(clip)
        if not any(s['codec_type']=='video' for s in info['streams']): raise ValueError("No video stream")
        stream=next(s for s in info['streams'] if s['codec_type']=='video')
        length=float(stream.get('duration') or info.get('format',{}).get('duration',0))
        conform=''
        if spans:
            frames=spans[j][1]-spans[j][0]
            if length*fps+1.01<frames:
                raise ValueError(f'Clip {j+1} is too short for its shot. Check the edit or source.')
            conform=f',tpad=stop_mode=clone:stop=1,trim=end_frame={frames}'
            total+=frames/fps
        else:
            total+=length
        cmd.extend(['-protocol_whitelist','file,pipe','-i',str(Path(clip).absolute())])
        filters.append(f'[{j}:v:0]setpts=PTS-STARTPTS,scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps}{conform},format=yuv420p,settb=1/{fps},setpts=N[v{j}]')
        if keep_audio:
            if not any(s['codec_type']=='audio' for s in info['streams']):
                raise ValueError(f'Clip {j+1} has no audio stream')
            samples=(round(spans[j][1]*48000/fps)-round(spans[j][0]*48000/fps)
                     if spans else round(round(length*fps)*48000/fps))
            filters.append(f'[{j}:a:0]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,'
                           f'apad,atrim=end_sample={samples},asetpts=N/SR/TB[a{j}]')
    n=len(clips)
    filters.append(''.join(f'[v{j}]' for j in range(n))+f'concat=n={n}:v=1:a=0,settb=1/{fps},setpts=N[film]')
    if keep_audio:
        filters.append(''.join(f'[a{j}]' for j in range(n))+f'concat=n={n}:v=0:a=1[native]')
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        target=Path(tmp)/'output.mp4'
        streams=['-map','[film]']
        if audio:
            info=probe(audio)
            if not any(s['codec_type']=='audio' for s in info['streams']): raise ValueError("Missing audio stream")
            if float(info['format'].get('duration',0))>total+.1:
                raise ValueError("Narration is longer than the video. Adjust shot lengths first.")
            cmd.extend(['-protocol_whitelist','file,pipe','-i',str(Path(audio).absolute())])
            streams.extend(['-map',f'{n}:a:0','-c:a','aac','-b:a','192k','-af',f'apad,atrim=end={total:.8f}'])
        elif keep_audio: streams.extend(['-map','[native]','-c:a','aac','-b:a','192k'])
        else: streams.append('-an')
        if srt:
            if Path(srt).suffix.lower()!='.srt': raise ValueError("Expected a UTF-8 SRT file")
            raw=Path(srt).read_text(encoding='utf-8-sig')
            if '-->' not in raw: raise ValueError("Invalid SRT")
            (Path(tmp)/'text.srt').write_text(raw,encoding='utf-8')
            if burn:
                from subtitle_fonts import font_for, subtitle_filter
                filters.append('[film]'+subtitle_filter('text.srt',font_for(raw,subtitle_font))+'[subbed]')
                streams[1]='[subbed]'
            else:
                cmd.extend(['-f','srt','-i','text.srt'])
                streams.extend(['-map',f'{n+int(bool(audio))}:s:0','-c:s','mov_text','-disposition:s:0','default'])
        cmd+=['-filter_complex',';'.join(filters),*streams,'-r',str(fps),'-c:v','libx264','-crf','17',
              '-pix_fmt','yuv420p','-movflags','+faststart',str(target)]
        subprocess.run(cmd,check=True,cwd=tmp)
        os.link(target,path)
    return path
