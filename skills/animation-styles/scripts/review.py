"""Compare decoded shots to a locked art reference, entirely on this machine."""
import base64
from fractions import Fraction
import html
from io import BytesIO
import math
import os
from pathlib import Path
import subprocess
import tempfile
from direction import film
from movie import probe, ffmpeg
from style import one
from timeline import frame_spans


def metadata(path):
    info=probe(path)
    stream=next((s for s in info['streams'] if s.get('codec_type')=='video'),None)
    if not stream:raise ValueError('Provide an input with a video stream')
    try:
        fps=float(Fraction(stream['avg_frame_rate']))
        duration=float(stream.get('duration') or info['format']['duration'])
    except (KeyError,ZeroDivisionError,ValueError):
        raise ValueError('Input needs a known frame rate and duration') from None
    if not math.isfinite(duration) or duration<=0 or not 1<=fps<=240:
        raise ValueError('Unsupported duration or frame rate')
    return stream,fps,duration


def still(video,out,at='last'):
    """Save an actual pose for a matching camera angle. Never upload automatically."""
    path=Path(out)
    if path.suffix.lower()!='.png' or os.path.lexists(path):raise ValueError('Use a new .png file')
    stream,fps,duration=metadata(video)
    src=Path(video).absolute()
    if at=='last':
        args=['-sseof',f'-{min(2,duration):.6f}'] if duration>2 else []
        args+=['-i',str(src),'-map','0:v:0','-vf','reverse','-frames:v','1']
    else:
        t=0. if at=='first' else float(at)
        if not 0<=t<duration:raise ValueError('Choose first, last or a time inside the video')
        args=['-ss',str(t),'-i',str(src),'-map','0:v:0','-frames:v','1']
    path.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        target=Path(folder)/'frame.png'
        cmd=ffmpeg()+['-protocol_whitelist','file,pipe',*args,'-update','1',str(target)]
        subprocess.run(cmd,check=True,stderr=subprocess.PIPE)
        if not target.is_file():raise ValueError('Frame unavailable at this timestamp')
        os.link(target,path)
    return path


def frames(video,spans,width,height):
    """Decode once. Pick an interior motion sample by adjacent luminance change."""
    import numpy as np
    from PIL import Image
    def encode(data):
        f=BytesIO()
        Image.frombytes('RGB',(width,height),data).save(f,'JPEG',quality=89)
        return base64.b64encode(f.getvalue()).decode('ascii')
    cmd=ffmpeg()+['-xerror','-protocol_whitelist','file,pipe','-i',str(Path(video).absolute()),
                  '-map','0:v:0','-an','-sn','-vf',f'scale={width}:{height}:flags=area',
                  '-pix_fmt','rgb24','-fps_mode','passthrough','-f','rawvideo','pipe:1']
    result=[]
    count=0
    size=width*height*3
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL) as p:
        try:
            for start,end in spans:
                first=last=previous=best=None
                best_value=-1.
                best_index=start
                changes=[]
                border=min(round((end-start)*.1),max(0,(end-start-3)//2))
                for i in range(start,end):
                    raw=p.stdout.read(size)
                    if len(raw)!=size:raise ValueError(f'The video ended before frame {i+1}. Check shot lengths.')
                    v=np.frombuffer(raw,np.uint8).reshape(height,width,3)[::6,::6].astype('float32')
                    light=v[:,:,0]*.2126+v[:,:,1]*.7152+v[:,:,2]*.0722
                    if first is None:first=raw
                    else:
                        score=float(np.abs(light-previous).mean())
                        changes.append(score)
                        if start+border<=i<end-border and score>best_value:
                            best_value=score
                            best=raw
                            best_index=i
                    previous=light
                    last=raw
                    count+=1
                candidates=[(start,first),(best_index,best or first),(end-1,last)]
                result.append(([(n,encode(frame)) for n,frame in candidates],
                               round(sum(changes)/max(1,len(changes)),2)))
            while p.stdout.read(size):count+=1
            if p.wait():raise ValueError('Frame decode failed')
        finally:
            if p.poll() is None:p.kill()
            p.stdout.close()
    return result,count


def review(video,data,out):
    from studio import reference
    path=Path(out)
    if path.suffix.lower()!='.html' or os.path.lexists(path):
        raise ValueError('Choose a new .html file')
    rows=film(data)
    style=one(rows[0]['style_id'])
    stream,fps,duration=metadata(video)
    spans=frame_spans(data,fps)
    if abs(spans[-1][1]-duration*fps)>1.01:
        raise ValueError('Video and edit durations disagree. Conform the cut with assemble --film first.')
    a,b=map(int,rows[0]['ratio'].split(':'))
    w,h=stream['width'],stream['height']
    if abs(h-w*b/a)>1.1:raise ValueError('Video aspect ratio differs from the director JSON')
    width=round(416*w/max(w,h))
    height=round(416*h/max(w,h))
    if min(width,height)<24:raise ValueError('Unsupported review aspect ratio')
    pictures,count=frames(video,spans,width,height)
    if count!=spans[-1][1]:
        raise ValueError(f'Decoded {count} frames, expected {spans[-1][1]}. Use a constant frame rate.')
    zh=rows[0]['language']=='zh'
    with tempfile.TemporaryDirectory() as tmp:
        refs=[base64.b64encode(reference(style,Path(tmp)/(str(q)+'.png'),q).read_bytes()).decode('ascii')
              for q in [False,True]]
    esc=html.escape
    lang='zh-CN' if zh else 'en'
    title=style['id']+' · '+(style['name'] if zh else style['title'])
    guide=('核对原画的线条、材质、明暗与角色标记。中间图按镜内相邻帧亮度变化选取，闪光或运镜也可能被选中。请人工确认动作峰值和风格。' if zh else
           'Compare ink, surface, light and recurring details to the studies. The middle sample uses a large change in brightness between adjacent frames. A flash or camera move can win. Verify poses and art direction by eye.')
    labels=['开头','运动抽帧','结尾'] if zh else ['In','Motion sample','Out']
    palette=''.join(f'<i style="background:{esc(hex_)}" title="{esc(hex_)}"></i>' for hex_ in style['palette'])
    media=''.join(f'<img alt="{title}" src="data:image/png;base64,{img}">' for img in refs)
    parts=[f"""<!doctype html><html lang="{lang}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<title>{esc(title)}</title>
<style>
*{{box-sizing:border-box}}body{{margin:auto;max-width:1320px;padding:24px;color:#302738;background:#f8f6f0;font:15px/1.55 system-ui,sans-serif}}
header,section{{display:grid;gap:12px}}header{{grid-template-columns:1fr 1fr 2.35fr;align-items:center}}
section{{grid-template-columns:repeat(3,1fr)}}img{{display:block;width:100%;object-fit:contain;border-radius:8px}}
figure{{margin:0}}p{{margin:8px 0}}h1,h2{{margin:0}}h2{{font-size:17px;font-weight:540}}small,figcaption{{color:#6b546d;font:13px/2.2 ui-monospace,monospace}}
i{{display:inline-block;width:17%;height:16px}}article{{border-top:1px solid #cabeca;margin-top:20px;padding-top:12px;break-inside:avoid}}b{{color:#ab3a29}}
@media(max-width:680px){{header{{grid-template-columns:1fr 1fr}}header div{{grid-column:1/-1}}section{{grid-template-columns:1fr}}body{{padding:14px}}}}
</style>
<header>{media}<div><h1>{esc(title)}</h1><small>{w} × {h} · {count} frames · {fps:g} fps · {duration:g}s</small>
<p>{esc(guide)}</p>{palette}<p>{esc(rows[0]['anchor']).replace(chr(10),'<br>')}</p></div></header>"""]
    for i,((samples,delta),row) in enumerate(zip(pictures,rows),1):
        flag=(' · 检查静止段' if zh else ' · Check held frames') if delta<.12 else ''
        parts.append(f'<article><h2><b>{i:02}</b> · {esc(row["scene"])}</h2><small>ΔY {delta:.2f}{flag}</small><section>')
        for label,(n,image) in zip(labels,samples):
            parts.append(f'<figure><img src="data:image/jpeg;base64,{image}" alt="{label}"><figcaption>{label} · #{n+1} · {n/fps:.3f}s</figcaption></figure>')
        parts.append('</section></article>')
    parts.append('</html>')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8') as f:f.write('\n'.join(parts))
    return path
