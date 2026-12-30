"""Stack the three eight-second Luna takes for side-by-side timing review on a phone."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

SHOTS=(('H01','层叠纸艺','Layered Papercut'),('B03','淡紫星航','Lilac Orbit'),('H08','像素网格','Pixel Grid'))


def font(role,size):
    mac=Path('/System/Library/Fonts')
    cjk=('Hiragino Sans GB.ttc',2)
    name,index={'title':('Supplemental/Songti.ttc',0),'cn':cjk,'id':('Menlo.ttc',1),
                'en':('Supplemental/Georgia Italic.ttf',0)}[role]
    fallback='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
    for p,i in ((os.environ.get('LUNA_FONT_'+role.upper()),0),(mac/name,index),(fallback,2),('C:/Windows/Fonts/msyh.ttc',0)):
        if p and Path(p).is_file():
            try:return ImageFont.truetype(str(p),size,index=i)
            except OSError:continue
    raise ValueError('Set LUNA_FONT_'+role.upper()+' to a local font that supports this text')


def compare(folder,result):
    paper,ink,red,mute='#F7F3E9','#202422','#AD3F26','#655E54'
    sheet=Image.new('RGB',(1080,1920),paper)
    draw=ImageDraw.Draw(sheet)
    draw.text((60,53),'一叶归航',ink,font('title',59),anchor='lm')
    draw.text((324,54),'A Little Passage',red,font('en',39),anchor='lm')
    draw.text((1020,53),'百变动画屋',ink,font('cn',28),anchor='rm')
    draw.line([(60,91),(1020,91)],'#CBC5B7',2)
    inputs=[]
    filters=[]
    for i,(style,zh,en) in enumerate(SHOTS,1):
        inputs.extend(['-i',str(folder/('luna-'+style+'.mp4'))])
        y=152+(i-1)*600
        draw.text((60,y-30),style,red,font('id',29),anchor='lm')
        draw.text((149,y-30),zh,ink,font('cn',29),anchor='lm')
        draw.text((1020,y-29),en,mute,font('en',28),anchor='rm')
        q='neighbor' if style=='H08' else 'lanczos'
        filters.append(f'[{i}:v]scale=960:540:flags={q},setsar=1[t{i}]')
        filters.append(f'[p{i-1}][t{i}]overlay=x=60:y={y}:shortest=1[p{i}]')
    filters.insert(0,'[0:v]format=yuv420p[p0]')
    filters.extend(['color=c=0xAD3F26:s=1080x6:r=24:d=8[bar]',
                    '[p3][bar]overlay=x=-1080+1080*(n/192):y=1914:shortest=1[result]'])
    with tempfile.TemporaryDirectory() as tmp:
        mat=Path(tmp)/'titles.png'
        sheet.save(mat)
        ff=['ffmpeg','-hide_banner','-v','error','-n','-nostdin','-loop','1','-framerate','24','-i',str(mat),*inputs]
        subprocess.run(ff+['-filter_complex',';'.join(filters),'-map','[result]','-an','-frames:v','192',
                       '-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(result)],check=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    compare(args.folder.resolve(),args.out.resolve())
