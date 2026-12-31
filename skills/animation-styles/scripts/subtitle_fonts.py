"""Check actual libass glyph coverage before baking captions into an immutable frame."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

CJK=re.compile(r'[\u2e80-\u303f\u3040-\u30ff\u3100-\u312f\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef\U00020000-\U000323af]')
BAD_GLYPH=re.compile(r'failed to find any fallback|no glyph|could not find (?:a )?glyph|\.lastresort|lastresort\.ttf',re.I)


def subtitle_filter(filename,family):
    if not re.fullmatch(r'[A-Za-z0-9_-]+\.srt',filename):
        raise ValueError('Use a simple local subtitle filename')
    if not isinstance(family,str) or not re.fullmatch(r'[\w .-]{1,90}',family) or not family.strip():
        raise ValueError('Use a font family name such as Noto Sans CJK SC')
    return ("subtitles="+filename+":charenc=UTF-8:force_style='Fontname="+family+
            ",FontSize=18,Outline=1.15,Shadow=0,MarginV=15,BorderStyle=1,OutlineColour=&H30141217'")


def families(text):
    if not CJK.search(text):
        return ['Arial','DejaVu Sans','Noto Sans','Arial Unicode MS']
    ja=bool(re.search('[ぁ-ヿ]',text))
    ko=bool(re.search('[가-힣]',text))
    preferred='KR' if ko else 'JP' if ja else 'SC'
    universal=['Noto Sans CJK '+preferred,'Noto Sans CJK SC','Noto Sans CJK JP','Source Han Sans SC']
    mac=(['Apple SD Gothic Neo'] if ko else ['Hiragino Sans'] if ja else [])+[
         'Heiti SC','Hiragino Sans GB','PingFang SC','Arial Unicode MS']
    win=(['Malgun Gothic'] if ko else ['Yu Gothic'] if ja else [])+['Microsoft YaHei','SimHei','Meiryo']
    return (mac+universal if sys.platform=='darwin' else win+universal if os.name=='nt' else
            universal+['WenQuanYi Zen Hei','IPAGothic','Droid Sans Fallback'])


def font_for(text,requested=None):
    """Render every unique visible character through the encoder used for the final movie."""
    from movie import ffmpeg
    chars=''.join(dict.fromkeys(c for c in text if ord(c)>32 and c not in '{}<>\\'))
    if not chars: raise ValueError('No caption characters to display')
    # Break long probes into cues to prevent off-screen clipping or an oversized libass image.
    from movie import stamp
    cues=[chars[i:i+96] for i in range(0,len(chars),96)]
    body='\n\n'.join(f'{i+1}\n{stamp(i*1000)} --> {stamp((i+1)*1000)}\n{s}'
                      for i,s in enumerate(cues))
    requested=requested or os.environ.get('ANIMATION_SUBTITLE_FONT')
    with tempfile.TemporaryDirectory() as d:
        Path(d,'probe.srt').write_text(body+'\n',encoding='utf-8')
        for family in dict.fromkeys([requested] if requested else families(text)):
            vf=subtitle_filter('probe.srt',family)
            cmd=ffmpeg()+['-loglevel','info','-f','lavfi','-i',f'color=black:s=640x360:r=1:d={len(cues)}',
                          '-vf',vf,'-f','null','-']
            p=subprocess.run(cmd,cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=45)
            log=p.stderr.decode('utf-8',errors='replace')
            if p.returncode:
                raise ValueError('Burned captions require FFmpeg with libass and UTF-8 SRT support')
            if 'fontselect:' in log and not BAD_GLYPH.search(log):
                return family
    raise ValueError('Missing subtitle glyphs. Install a font covering the whole text, such as Noto Sans CJK SC, '
                     'select it with --subtitle-font, or remove --burn to keep editable captions.')
