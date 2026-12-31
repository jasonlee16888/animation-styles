"""48 kHz dialogue edit. Retain dry voice stems, mix the score under speech and preserve video frames."""
from contextlib import ExitStack
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import wave

import numpy as np

from dubbing import RATE
from movie import ffmpeg, probe, stamp
from voices import NARRATOR

STEMS=tuple(f'speaker-{n:02d}.wav' for n in range(1,8))
OUTPUTS=(*STEMS,'dialogue.wav','mix.wav','dub.srt','mouth.json','dubbed.mp4','manifest.json')


def _writer(path,channels=1):
    out=wave.open(str(path),'wb')
    out.setnchannels(channels)
    out.setsampwidth(2)
    out.setframerate(RATE)
    return out


def _pcm(samples):
    return np.round(np.clip(samples,-1,1)*32767).astype('<i2').tobytes()


def _db(gain):
    return 10**(gain/20.)


def _format(raw):
    if raw.startswith((b'RIFF',b'RF64')) and raw[8:12]==b'WAVE': return 'wav'
    if raw.startswith(b'fLaC'): return 'flac'
    if raw.startswith(b'OggS'): return 'ogg'
    if raw.startswith(b'ID3') or (raw[0]==255 and raw[1]&224==224): return 'mp3'
    raise ValueError('Expected encoded WAV, MP3, FLAC or Ogg speech')


def _decode(raw):
    if len(raw)<32: raise ValueError('Truncated speech')
    fmt=_format(raw)
    cmd=ffmpeg()+['-xerror','-protocol_whitelist','pipe','-f',fmt,'-i','pipe:0','-map','0:a:0',
                  '-ar',str(RATE),'-ac','1','-t','301','-f','f32le','pipe:1']
    result=subprocess.run(cmd,input=raw,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=90)
    if result.returncode or not result.stdout: raise ValueError('Cannot decode this line. Inspect the original take.')
    sig=np.frombuffer(result.stdout,dtype='<f4')
    if len(sig)>RATE*300 or not np.isfinite(sig).all():
        raise ValueError('Split takes longer than five minutes or replace malformed audio')
    return sig


def _edge_trim(y):
    """Trim only near-zero boundaries. Retain the lead-in, consonants and natural release."""
    active=np.flatnonzero(np.abs(y)>.001)
    if not len(active) or np.max(np.abs(y))<.003:
        raise ValueError('Silent or unusably quiet recording')
    return y[max(0,int(active[0]) - round(RATE*.018)):int(active[-1])+round(RATE*.055)+1]


def _tempo(y,speed,pitch=0):
    if speed==1 and pitch==0: return y
    changed=round(RATE*2**(pitch/12))
    adjust=speed*RATE/changed
    filters=[f'asetrate={changed}',f'aresample={RATE}']
    while adjust<.5 or adjust>2:
        factor=.5 if adjust<.5 else 2.
        filters.append(f'atempo={factor}')
        adjust/=factor
    filters.append(f'atempo={adjust:.9f}')
    cmd=ffmpeg()+['-f','f32le','-ar',str(RATE),'-ac','1','-i','pipe:0','-af',','.join(filters),'-f','f32le','pipe:1']
    # Give the time stretcher space for its last analysis window.
    raw=np.pad(y,(0,round(.10*RATE))).astype('<f4').tobytes()
    data=subprocess.run(cmd,input=raw,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=45).stdout
    return _edge_trim(np.frombuffer(data,dtype='<f4'))


def _level(y,db):
    # Gate at 20 ms so an intentional pause does not amplify the entire take.
    size=RATE//50
    padded=np.pad(y,(0,(-len(y))%size)).reshape(-1,size)
    powers=(padded.astype('float64')**2).mean(axis=1)
    voiced=powers[powers>max(powers.max()*1e-3,1e-8)]
    if not voiced.size: raise ValueError('Silent take')
    gain=min(_db(-20+db)/math.sqrt(voiced.mean()), _db(-2)/float(np.max(np.abs(y))),_db(28))
    out=y*gain
    ramp=min(len(y)//3,round(RATE*.003))
    if ramp:
        edge=np.linspace(0,1,ramp)
        out[:ramp]*=edge
        out[-ramp:]*=edge[::-1]
    return out


def prepare(work,row,v,raw,cached,fit,audition=False):
    y=_edge_trim(_decode(raw))
    y=_tempo(y,v['speed'],v['pitch'])
    length=len(y)
    window=row['end_sample']-row['start_sample']
    factor=1.
    if not audition and length>window:
        if fit>1 and length/window<=fit:
            factor=min(fit,length/window*1.008)
            short=_tempo(y,factor)
            if len(short)>window and factor<fit:
                factor=fit
                short=_tempo(y,factor)
            y=short
        if len(y)>window:
            raise ValueError(f'Take needs {length/RATE:.3f}s, only {window/RATE:.3f}s available. '
                             'Lengthen the slot, shorten the line or allow --fit up to 1.25. The take was not cut.')
    if len(y)<RATE*.04: raise ValueError('Take shorter than 40 ms')
    y=_level(y,v['gain_db'])
    pcm=_pcm(y)
    with _writer(work/(row['id']+'.wav')) as stream: stream.writeframes(pcm)
    fields=('id','index','speaker','voice_id','provider','shot','text','subtitle','kind','visemes','start_sample','end_sample','take')
    info={k:row[k] for k in fields}
    info.update(cached=cached,samples=len(y),end_voice=row['start_sample']+len(y),
                source_samples=length,fit=round(factor,6),
                source_sha256=hashlib.sha256(raw).hexdigest(),audio_sha256=hashlib.sha256(pcm).hexdigest())
    return info


def caption_text(row,labels=False):
    text=' '.join((row.get('subtitle') or row['text']).splitlines())
    if labels and row['speaker']!=NARRATOR:
        return '['+row['speaker']+'] '+text
    return text


def preflight(layout,video,music,effects,burn,subtitle_font=None,speaker_labels=False):
    font=None
    if subtitle_font and not burn: raise ValueError('Use --subtitle-font with --burn')
    for path in (video,music,effects):
        if path and not path.is_file(): raise ValueError('Missing media file '+path.name)
    if video:
        info=probe(video)
        track=next((s for s in info['streams'] if s.get('codec_type')=='video'),None)
        if not track: raise ValueError('No picture in --video')
        length=float(track.get('duration') or info['format']['duration'])
        fps=layout['fps']
        if track.get('avg_frame_rate') in ('0/0','N/A',None):
            raise ValueError('Use a constant-rate edit')
        rate=float(Fraction(track['avg_frame_rate']))
        if abs(rate-fps)>.0005 or abs(length-layout['seconds'])>.5/fps or (
                track.get('nb_frames','N/A')!='N/A' and int(track['nb_frames'])!=layout['frames']):
            raise ValueError(f"Expected {layout['frames']} frames at {fps} fps. Conform the video to the film edit first.")
        if burn:
            from subtitle_fonts import font_for
            font=font_for(' '.join(caption_text(row,speaker_labels) for row in layout['lines']),subtitle_font)
    for path in (music,effects):
        if path and not any(s.get('codec_type')=='audio' for s in probe(path)['streams']):
            raise ValueError('Missing audio stream in '+path.name)
    return font


def _bed(path,dest,total):
    # Keep stereo music and effects. Do not loop brief user-provided audio.
    if not path: return None
    subprocess.run(ffmpeg()+['-protocol_whitelist','file,pipe','-i',str(path.absolute()),'-map','0:a:0',
                    '-ar',str(RATE),'-ac','2','-c:a','pcm_s16le','-t',f'{total/RATE:.9f}',str(dest)],
                    stderr=subprocess.PIPE,check=True)
    return dest


def _chunk(stream,n):
    if stream is None: return 0.
    frames=np.frombuffer(stream.readframes(n),dtype='<i2').reshape(-1,2).astype(np.float32)/32768
    if len(frames)<n: frames=np.pad(frames,((0,n-len(frames)),(0,0)))
    return frames


def _mouth(row,y,fps):
    """Use line-relative art direction or an approximate acoustic envelope, never a random talking loop."""
    start=row['start_sample']
    left=start*fps//RATE
    right=math.ceil(row['end_voice']*fps/RATE)
    keys=row['visemes']
    rms=[]
    timbre=[]
    # Center a short measurement window on each output frame, even at high frame rates.
    for f in range(left,right):
        center=round((f+.5)*RATE/fps)-start
        half=max(round(.012*RATE),round(RATE/(2*fps)))
        part=y[max(0,center-half):max(0,center+half)]
        rms.append(float(np.sqrt(np.mean(part**2))) if len(part) else 0.)
        if keys or len(part)<64:
            timbre.append(0.)
        else:
            win=part[::3]
            power=np.abs(np.fft.rfft(win*np.hanning(len(win))))**2
            hz=np.fft.rfftfreq(len(win),3/RATE)
            speech=(hz>250)&(hz<5100)
            timbre.append(float(np.sum(hz[speech]*power[speech])/(1e-9+np.sum(power[speech]))))
    ref=max(.01,np.percentile(rms,94))
    values=[]
    shapes=[]
    cue=-1
    for n,energy in enumerate(rms):
        t=((left+n+.5)/fps-start/RATE)
        while cue+1<len(keys) and keys[cue+1][0]<=t:cue+=1
        value=min(1,max(0,(energy/ref-.065)/.935)**.72)
        if value<.055:
            pose='closed'
        elif cue>=0:
            pose=keys[cue][1]
        else:
            # Coarse visual classes, not phoneme alignment. Quiet fricatives get a narrow jaw.
            c=timbre[n]
            pose=('teeth' if c>2550 else 'small' if value<.25 else 'round' if 0<c<810 else
                  'wide' if c>1530 else 'open')
        if pose=='closed':value=0.
        elif pose=='teeth':value=min(.26,value)
        elif pose=='small':value=min(.49,value)
        values.append(round(value,3))
        shapes.append(pose)
    return dict(id=row['id'],speaker=row['speaker'],first_frame=left,open=values,shape=shapes,
                method='directed' if keys else 'acoustic')


def _mix(work,layout,lines,music,effects,music_db,effects_db,duck_db):
    total=layout['samples']
    cast=dict.fromkeys(l['speaker'] for l in lines)
    stems=dict(zip(cast,STEMS))
    paths=[_bed(p,work/f'bed-{i}.wav',total) for i,p in enumerate((music,effects))]
    peak=0.
    with ExitStack() as stack:
        beds=[stack.enter_context(wave.open(str(p),'rb')) if p else None for p in paths]
        combined=stack.enter_context(_writer(work/'mix.wav',2))
        dry=stack.enter_context(_writer(work/'dialogue.wav'))
        speakers={k:stack.enter_context(_writer(work/n)) for k,n in stems.items()}
        mouths=[]
        last_index=-1
        for offset in range(0,total,RATE):
            count=min(RATE,total-offset)
            dialogue=np.zeros(count,dtype=np.float32)
            solo={who:np.zeros(count,dtype=np.float32) for who in cast}
            times=np.arange(offset,offset+count,dtype=np.int64)
            depth=np.zeros(count,dtype=np.float32)
            for row in lines:
                a,b=row['start_sample'],row['end_voice']
                if b+.32*RATE<=offset: continue
                if a-.08*RATE>=offset+count: break
                if music:
                    env=np.minimum(1+(times-a)/(.08*RATE),1+(b-times)/(.32*RATE))
                    depth=np.maximum(depth,np.clip(env,0,1))
                lo=max(offset,a)
                hi=min(offset+count,b)
                if hi<=lo: continue
                if last_index!=row['index']:
                    with wave.open(str(work/(row['id']+'.wav')),'rb') as src:
                        signal=np.frombuffer(src.readframes(src.getnframes()),dtype='<i2').astype(np.float32)/32768
                    last_index=row['index']
                    if row['kind']=='onscreen': mouths.append(_mouth(row,signal,layout['fps']))
                dialogue[lo-offset:hi-offset]=signal[lo-a:hi-a]
                solo[row['speaker']][lo-offset:hi-offset]=signal[lo-a:hi-a]
            dry.writeframesraw(_pcm(dialogue))
            for who,stream in speakers.items(): stream.writeframesraw(_pcm(solo[who]))
            base=_chunk(beds[0],count)*_db(music_db-duck_db*depth[:,None])
            fx=_chunk(beds[1],count)*_db(effects_db)
            stereo=np.repeat(dialogue[:,None],2,axis=1)+base+fx
            # A soft knee affects peaks only; identical gain for left and right keeps stereo placement.
            top=np.max(np.abs(stereo),axis=1,keepdims=True)
            limit=np.minimum(.80,top)+.14*np.tanh(np.maximum(top-.80,0)/.14)
            stereo*=limit/np.maximum(top,1e-12)
            peak=max(peak,float(np.max(np.abs(stereo))))
            combined.writeframesraw(_pcm(stereo))
    if len(mouths)!=sum(row['kind']=='onscreen' for row in lines) or peak<.001: raise ValueError('Mix failed the line-count or signal check')
    with wave.open(str(work/'mix.wav')) as mix:
        if mix.getnframes()!=total: raise ValueError('Incorrect mix duration')
    _save(work/'mouth.json',dict(fps=layout['fps'],frames=layout['frames'],
                                 units='0 closed, 1 open, zero outside each on-screen line',lines=mouths))
    return stems,round(20*math.log10(peak),3)


def _save(path,data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')


def _captions(work,lines,speaker_labels=False):
    rows=[]
    for row in lines:
        a,b=row['start_sample'],row['end_voice']
        end=min(row['end_sample'],max(a+int(.7*RATE),b+int(.10*RATE)))
        label=caption_text(row,speaker_labels)
        rows.append(f"{row['index']}\n{stamp(round(a*1000/RATE))} --> {stamp(round(end*1000/RATE))}\n{label}")
    (work/'dub.srt').write_text('\n\n'.join(rows)+'\n',encoding='utf-8')


def _mux(work,video,layout,font):
    from subtitle_fonts import subtitle_filter
    cmd=ffmpeg()+['-protocol_whitelist','file,pipe','-i',str(video.absolute()),'-i','mix.wav']
    if font:
        cmd+=['-map','0:v:0','-map','1:a:0','-vf',subtitle_filter('dub.srt',font),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p']
    else:
        cmd+=['-i','dub.srt','-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:s','mov_text',
              '-disposition:s:0','default','-c:v','copy']
    cmd+=['-map_metadata','-1','-c:a','aac','-b:a','192k','-movflags','+faststart','dubbed.mp4']
    subprocess.run(cmd,cwd=work,check=True,stderr=subprocess.PIPE)
    info=probe(work/'dubbed.mp4')
    streams={s['codec_type']:s for s in info['streams']}
    if 'video' not in streams or 'audio' not in streams: raise ValueError('Incomplete dubbed movie')
    if abs(float(streams['audio']['duration'])-layout['seconds'])>.03:
        raise ValueError('Muxed track drifted from the edit')
    preflight(layout,work/'dubbed.mp4',None,None,False)


def finish(work,layout,ready,video,music,effects,music_db,effects_db,duck_db,font,speaker_labels=False):
    stems,peak=_mix(work,layout,ready,music,effects,music_db,effects_db,duck_db)
    _captions(work,ready,speaker_labels)
    if video: _mux(work,video,layout,font)
    manifest={k:layout[k] for k in ('style','fps','frames','seconds','samples','sample_rate','voices','usage')}
    manifest.update(subtitle_font=font,speaker_labels=speaker_labels,format='animation-styles.mix.v1',lines=ready,stems=stems,peak_dbfs=peak,
                    music_db=music_db if music else None,duck_db=duck_db if music else None,
                    effects_db=effects_db if effects else None,
                    synthetic_speech=any(row['mode']!='recorded' for row in layout['lines']))
    _save(work/'manifest.json',manifest)
