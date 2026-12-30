"""寄往昨天 · Yesterday's Post. 72 seconds at 24 fps.
Original layered cel animation for Anime Studio B03. No network at render time.
Render a proof or a shot using the command-line entry below.
"""
import os, sys, subprocess, json, math, argparse, random, shutil, time
from pathlib import Path
from math import pi, tau, sin, cos, atan2, exp, sqrt, hypot
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent if HERE.name=='工程' else HERE
ART=ROOT/'原画'
OUT=ROOT/'检查'
W,H,FPS=1280,720,24
S=1.
INK='#2d1c44'
PALE='#fff2d6'
GOLD='#ffa74a'
TEAL='#66fbec'
# Cut boundaries are absolute delivery frames, matching music changes and foley.
CUTS=[0, 3.25,6.25,10.5,14,17.5,21.25,24,28,31.5,34.5,37.5,39.5,40.5,42.5,44.75,
      47.5,50.5,53.75,56.75,59.5,62.75,66.25,69,72]
LABELS=['逆时来信','夜班邮差','落款','熄灯','末班渡船','出发','迎风','穿越星门','灯塔',
        '故障','取出电池','决定','起跳','腾空','接通','重燃','坠落','接住她','乘客','劫后',
        '回信','落笔','重寄','寄往昨天']
CAPTIONS=[
(.45,3.12,'午夜前，我收到一封明天寄来的信。'),
(3.53,6.08,'寄件人那一栏，写着我的名字。'),
(10.85,13.8,'风暴来了。航道灯一盏接一盏地灭了。'),
(14.15,17.28,'「末班渡船呼救！船上有三十七人。」'),
(17.95,20.9,'「没有灯，我们找不到回家的路。」'),
(24.5,27.5,'最后一座灯塔，就在风暴中心。'),
(31.85,34.25,'灯塔的电池耗尽了。'),
(34.72,37.32,'能换上的，只有我飞车里这一块。'),
(38.04,39.92,'那我怎么回去？'),
(47.88,50.22,'我没来得及想。'),
(51.75,53.6,'「邮差，接住你啦！」'),
(54.12,56.56,'原来，也有人为我留了灯。'),
(59.81,62.47,'过了零点，我知道该给谁写信了。'),
(66.27,68.88,'收件人，四分钟前的我。')]
def clamp(t,lo=0.,hi=1.):return max(lo,min(hi,t))
def smooth(q):
    v=clamp(q);return v*v*(3.-2.*v)
def ease(a,b,t):return smooth((t-a)/(b-a))
def mix(a,b,t):return a+(b-a)*t
def damp(t,f=4):return exp(-f*max(t,0))*sin(15*max(t,0))
def px(v):return round(v*S)
def point(p):return (px(p[0]),px(p[1]))
def box(p):return tuple(map(px,p))
def rgba(color,alpha=255):
    if isinstance(color,str):c=bytes.fromhex(color[1:]);return (*c,int(clamp(alpha,0,255)))
    return tuple(color[:3])+(int(clamp(alpha,0,255)),)
def canvas(color=INK):return Image.new('RGB',(px(W),px(H)),color)
def poly(draw,points,col):draw.polygon([point(p) for p in points],fill=col)
def line(draw,points,col,w=1.5):draw.line([point(p) for p in points],fill=col,width=max(1,px(w)),joint='curve')
def disk(draw,x,y,rx,fill,ry=None,edge=None,w=1):
    b=ry or rx
    draw.ellipse(box((x-rx,y-b,x+rx,y+b)),fill=fill,outline=edge,width=max(1,px(w)))
def rect(draw,x,y,w,h,fill,edge=None,stroke=1,r=0):
    draw.rounded_rectangle(box((x,y,x+w,y+h)),radius=max(0,px(r)),fill=fill,outline=edge,width=max(1,px(stroke)))
def star(draw,x,y,r,col,w=.28):
    poly(draw,[(x,y-r),(x+w*r,y-w*r),(x+r*.81,y),(x+w*r,y+w*r),
               (x,y+r),(x-w*r,y+w*r),(x-r*.81,y),(x-w*r,y-w*r)],col)

@lru_cache(maxsize=52)
def font(name,n):
    # The fonts are supplied by the rendering machine, not distributed here.
    table={'text':('Hiragino Sans GB.ttc',2),'serif':('Supplemental/Songti.ttc',1),
           'light':('Supplemental/Songti.ttc',3),'title':('Supplemental/Songti.ttc',0),
           'num':('Menlo.ttc',1),'ital':('Supplemental/Georgia Italic.ttf',0)}
    f,i=table[name]
    custom=os.environ.get('FILM_FONT_'+name.upper())
    if custom:return ImageFont.truetype(custom,n)
    options=[('/System/Library/Fonts/'+f,i)]
    if name in ('num','ital'):
        options.extend([('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',0),('C:/Windows/Fonts/consola.ttf',0)])
    else:
        regular='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
        book='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
        options.extend([(regular if name=='text' else book,2),(regular,2),
                        ('C:/Windows/Fonts/msyh.ttc',0),('C:/Windows/Fonts/simsun.ttc',0)])
    for file,index in options:
        if Path(file).is_file():return ImageFont.truetype(file,n,index=index)
    raise OSError('Set FILM_FONT_'+name.upper()+' to a font supporting the required glyphs.')

def label(draw,x,y,text,size,col,kind='text',anchor='mm',outline=0,shadow=INK):
    draw.text(point((x,y)),text,fill=col,font=font(kind,max(px(size),6)),anchor=anchor,
              stroke_width=px(outline),stroke_fill=shadow)

@lru_cache(maxsize=24)
def plate(name):
    with Image.open(ART/(name+'.png')) as im:
        return im.convert('RGBA' if 'A' in im.getbands() else 'RGB')

@lru_cache(maxsize=20)
def scale_cel(key,w):
    im=plate(key)
    target=w,round(im.height*w/im.width)
    if im.size==target:return im
    return im.resize(target,Image.Resampling.LANCZOS if w<im.width else Image.Resampling.BICUBIC)


def composite(bg,fg,x,y):
    # Offscreen culling avoids processing invisible parts of a close pass.
    x,y=int(x),int(y)
    a=max(-x,0);b=max(-y,0);c=min(bg.width-x,fg.width);d=min(bg.height-y,fg.height)
    if a>=c or b>=d:return
    if (a,b,c,d)!=(0,0,*fg.size):fg=fg.crop((a,b,c,d))
    bg.paste(fg,(x+a,y+b),fg if fg.mode=='RGBA' else None)


def sprite(bg,key,x,y,w,angle=0,alpha=1,shade=0,pivot=(.5,.5),cel=None):
    """Place a rigid cel against independently projected depth layers."""
    if w<=1 or alpha<=0:return
    if cel is None:
        src=scale_cel(key,max(px(w),2))
    else:src=cel
    ww,hh=src.size
    ox,oy=ww*(.5-pivot[0]),hh*(.5-pivot[1])
    cx,cy=px(x)+ox*cos(angle)-oy*sin(angle),px(y)+ox*sin(angle)+oy*cos(angle)
    if shade:
        src=src.copy()
        a=src.getchannel('A')
        src=Image.blend(src,Image.new(src.mode,src.size,'#251840'),clamp(shade))
        src.putalpha(a)
    if alpha<.999:
        src=src.copy()
        if src.mode=='RGBA':src.putalpha(src.getchannel('A').point(lambda v:int(v*clamp(alpha))))
        else:src.putalpha(int(alpha*255))
    if abs(angle)>.001:
        src=src.rotate(-math.degrees(angle),resample=Image.Resampling.BICUBIC,expand=True)
    composite(bg,src,cx-src.width//2,cy-src.height//2)


def locate(x,y,w,key,u,v,angle=0,pivot=(.5,.5)):
    im=plate(key)
    dx,dy=(u-pivot[0])*w,(v-pivot[1])*w*im.height/im.width
    return x+dx*cos(angle)-dy*sin(angle), y+dx*sin(angle)+dy*cos(angle)


@lru_cache(maxsize=8)
def mist(color):
    u,v=np.mgrid[-1:1:384j,-1:1:384j]
    r=u*u+v*v
    value=np.clip((np.exp(-r*5)*.47+np.exp(-r*24)*.36+np.exp(-r*143)*.21-.003)*255,0,255)
    im=Image.new('RGBA',(384,384),color);im.putalpha(Image.fromarray(value.astype(np.uint8)))
    return im


def glow(bg,x,y,r,col='#ff9b45',power=.6,sy=None):
    if power<=.002 or r<=0:return
    h=sy or r
    if x+r<0 or y+h<0 or x-r>W or y-h>H:return
    im=mist(col).resize((max(px(r*2),2),max(px(h*2),2)),Image.Resampling.BILINEAR)
    if power<.998:im.putalpha(im.getchannel('A').point(lambda n:int(n*power)))
    composite(bg,im,px(x-r),px(y-h))


def tint(im,col,power):
    power=clamp(power)
    if power<.002:return
    im.paste(col,(0,0,*im.size),Image.new('L',im.size,round(255*power)))


def sky(t,center=.44,storm=0,horizon=.0):
    # Dome is at infinity. Tiny glints change exposure on independent clocks.
    im=canvas()
    w=round(1921*1.06)
    a=scale_cel('skylight',px(w))
    x=-(w-W)*center
    y=-(w*a.height/a.width-H)*(.49+horizon)
    composite(im,a,px(x),px(y))
    R=random.Random(153)
    g=ImageDraw.Draw(im,'RGBA')
    for i in range(112):
        u,v=R.uniform(-220,W+190),R.uniform(0,568)
        u-=center*92
        s=(sin(t*R.uniform(1.2,4.8)+i*32)+1)*.5
        r=R.uniform(.4,2.2)*(s+.38)
        if i%7==0:star(g,u,v,r*2,rgba('#fff9e7',215*s))
        else:disk(g,u,v,r,rgba('#ffeded',160*s))
    if storm>0:
        a=scale_cel('storm',px(1960))
        x=int((a.width-im.width)*clamp(center))
        y=int((a.height-im.height)*clamp(.47+horizon))
        q=a.crop((x,y,x+im.width,y+im.height))
        if storm>=.999:im=q
        else:im=Image.blend(im,q,storm)
    return im


def city(bg,t,dx=0,y=547,w=1770,alpha=1):
    # Matte is wider than the view, and continues through both screen edges.
    sprite(bg,'town',W*.5+clamp(dx,-(w-W)/2,(w-W)/2),y,w,alpha=alpha)
    g=ImageDraw.Draw(bg,'RGBA')
    for n in range(8):
        u=((n*303+t*(22+(n%3)*14)+dx+180)%1730)-230
        v=430+56*sin(1.2+n*16)+8*sin(t*1.5+n)+y-547
        k=3+n%3
        disk(g,u,v,k,rgba('#58426e',alpha*175),k*.48)
        line(g,[(u-k*.5,v),(u-k*5,v)],rgba('#fddbc2',alpha*116),.9)
        disk(g,u+k*.45,v,1,rgba('#fff0aa',alpha*255))


def dust(bg,t,rate=60,direction=0,amount=120,wind=0,bright=1,seed=19):
    """Track three independent spray depths in screen projection."""
    R=random.Random(seed)
    d=ImageDraw.Draw(bg,'RGBA')
    for i in range(amount):
        z=R.uniform(.35,1.62)
        a=direction+.02*sin(t+i)
        x=(R.uniform(0,1780)-rate*t*z*cos(a))%1780-250
        y=(R.uniform(0,1000)+t*z*(rate*sin(a)+wind))%1000-150
        k=max(1,rate*z*z*.028)
        color=R.choice(['#fff7ec','#ddd5ff','#fff1d5','#ffbb6c'])
        alpha=bright*R.uniform(80,198)*(.75+.25*sin(t*3+i))
        if k>4:
            line(d,[(x,y),(x+k*cos(a),y-k*sin(a))],rgba(color,alpha),z*1.5)
        elif i%9==0:star(d,x,y,3.6*z,rgba(color,alpha))
        else:disk(d,x,y,1.33*z,rgba(color,alpha))


def spark_shower(bg,t,origin,speed=1,seed=9,n=68):
    R=random.Random(seed)
    g=ImageDraw.Draw(bg,'RGBA')
    for i in range(n):
        age=t-R.uniform(0,.24)
        a=R.uniform(-pi,pi)
        dur=R.uniform(.32,1.24)
        if not 0<age<dur:continue
        v=speed*R.uniform(150,780)
        def path(h):
            return origin[0]+v*h*cos(a),origin[1]+v*h*sin(a)+h*h*272
        col=R.choice(['#fff5d1','#ffd06c','#ff8448'])
        line(g,[path(age),path(max(0,age-.032))],rgba(col,233*(1-age/dur)),R.uniform(1.1,4.3))
        if i%5==1:star(g,*path(age),5,col)


def bolt(bg,t,at,x,seed=19):
    f=t-at
    if not 0<=f<.43:return
    power=exp(-f*11)+.47*exp(-abs(f-.167)*25)
    R=random.Random(seed)
    tint(bg,'#cdbafb',power*.36)
    d=ImageDraw.Draw(bg,'RGBA')
    def fork(tx,ty,len_,length,slope):
        pts=[(tx,ty)]
        for j in range(len_):
            tx+=slope+R.uniform(-45,45)
            ty+=length*R.uniform(.55,1.47)
            pts.append((tx,ty))
            if j%5==2 and len_>10:fork(tx,ty,6,length*.59,R.uniform(-31,31))
        for w,c in [(20,30),(8,90),(3,250)]:
            line(d,pts,rgba('#fff5ff',power*c),w*(1 if len_>10 else .46))
    fork(x,-40,18,31,11)


def rim(bg,t,turn=.0):
    # Animated near field aperture used as a physical wipe.
    d=ImageDraw.Draw(bg,'RGBA')
    r=68
    for j in (-1,1):
        x=(1280 if j>0 else 0)+j*(45-30*sin(t*1.3))
        poly(d,[(x-j*r,-50),(x-j*12,261),(x-j*20,398),(x-j*148,800),(x+200*j,800),(x+200*j,-80)],INK)
        line(d,[(x-j*(r-15),-50),(x,261),(x-8*j,398),(x-j*128,800)],'#776189',11)
        for i in range(4):disk(d,x-j*24,482+i*24,4,TEAL)


# The scarf has two anchored, length-constrained strips. Normals, width and return
# folds react to waves travelling down each strip. Never stretch a painted scarf.
def silk(bg,t,x,y,length,direction=pi,speed=6.2,bend=0,weight=.08):
    d=ImageDraw.Draw(bg,'RGBA')
    for j in (1,0):
        n=47
        size=length*(.64 if j else 1.)
        a=x;b=y
        top=[];bottom=[];center=[]
        for i in range(n+1):
            u=i/n
            phase=speed*t-10*u+.7*sin(t*2.42-u*6)+j*1.25
            theta=direction+bend*u+(.17+.48*u)*sin(phase)+.096*cos(phase*1.92)-j*.37
            c,s=cos(theta),sin(theta)
            half=size*(.061-.03*u+.031*sin(pi*u))*(.68+.31*sin(phase-1.34))
            half*=.95 if j else 1
            top.append((a-s*half,b+c*half))
            center.append((a,b))
            bottom.append((a+s*half,b-c*half))
            a+=c*size/n
            b+=(s+weight*u)*size/n
        poly(d,top+bottom[::-1],('#c85014' if j else '#f78b1d'))
        for i in range(n):
            c=.35+sin(t*speed-i*.245-1+j)
            poly(d,[top[i],top[i+1],center[i+1],center[i]],rgba('#ffd069' if c>.4 else '#812020',119 if c<.4 else 96))
            if c<-.31:poly(d,[bottom[i],bottom[i+1],center[i+1],center[i]],rgba('#6b2746',78))
        line(d,top+bottom[::-1]+[top[0]],INK,max(1,length*.0085))
        line(d,top[7:25],'#ffd66a',max(1,length*.005))


def wing_light(bg,x,y,w,t,c='#ffba58'):
    glow(bg,x,y,w,c,.67+.08*sin(23*t))
    glow(bg,x,y,w*1.4,'#fff1ac',.28,w*.07)
    d=ImageDraw.Draw(bg,'RGBA')
    star(d,x,y,w*.093,rgba('#ffffdc',220))


def jet(bg,x,y,w,a,t):
    d=ImageDraw.Draw(bg,'RGBA')
    pulse=1+.07*sin(t*63)+.055*cos(t*81)
    def ray(l,h,alpha,color,phase):
        p=[];q=[]
        for i in range(27):
            u=i/26
            r=(1-u)**.75
            v=sin(t*37+phase+u*13)*u*.26
            for arr,sign in [(p,-1),(q,1)]:
                dy=w*h*r*(sign*(1+.16*sin(i+phase+t*52))+v)
                dx=-w*l*u*pulse
                arr.append((x+dx*cos(a)-dy*sin(a),y+dy*cos(a)+dx*sin(a)))
        poly(d,p+q[::-1],rgba(color,alpha))
    ray(.41,.038,95,'#ff6b31',.7)
    ray(.32,.022,179,'#ffcb5a',4.7)
    ray(.18,.014,230,'#fffbdf',2.2)
    glow(bg,x,y,w*.14,'#ffd581',.81)
    R=random.Random(811)
    for j in range(24):
        v=(R.random()+t*R.uniform(1.9,4.1))%1
        h=(R.random()-.5)*w*(.03+.07*v)
        line(d,[(x-cos(a)*w*u*.46-h*sin(a),y-sin(a)*w*u*.46+h*cos(a)) for u in (v,v+.023)],
             rgba('#fff6a4',218*(1-v)),w*.0026)


# Cel coordinates in the original ink registration. Cover shapes stay inside the
# face silhouette. Lash contours follow the moving lid rather than scaling an eye.
EYES={
'reading':((600,320),[
([(44,53),(68,41),(88,39),(109,39),(133,43),(151,52),(165,59),(149,86),(129,117),(120,123),(96,122),(66,105),(48,78)],[(60,65),(118,16),(146,60)],[(61,85),(92,111),(134,103)],-1),
([(215,122),(221,92),(237,77),(257,64),(269,62),(280,67),(290,67),(281,81),(288,82),(279,91),(258,123),(244,134),(231,137),(218,134)],[(224,99),(261,42),(278,81)],[(222,119),(237,129),(265,107)],1)]),
'writing':((500,340),[
([(40,49),(70,46),(112,52),(139,57),(159,76),(146,99),(130,114),(85,103),(70,87)],[(59,57),(114,47),(152,74)],[(64,77),(91,106),(139,97)],-1),
([(233,108),(256,91),(275,89),(304,94),(326,97),(325,115),(292,137),(276,143),(236,132)],[(237,108),(275,82),(311,111)],[(236,122),(277,142),(306,119)],1)]),
'pilot':((1000,360),[
([(46,41),(76,33),(98,41),(118,48),(139,65),(151,83),(142,106),(129,135),(109,124),(77,103),(60,86)],[(61,61),(96,31),(146,78)],[(63,77),(96,106),(138,103)],-1)]),
'catch':((680,240),[
([(23,128),(39,101),(73,83),(102,77),(118,81),(130,99),(131,131),(122,135),(82,145),(56,147),(26,144)],[(43,131),(85,51),(127,100)],[(46,128),(85,134),(123,104)],-1),
([(203,100),(202,72),(217,56),(235,53),(252,52),(261,77),(250,110),(235,114),(219,119)],[(205,90),(218,34),(251,71)],[(206,95),(224,106),(251,87)],1)]),
'courier':((820,90),[
([(23,51),(40,39),(57,35),(68,43),(59,73),(41,71),(26,59)],[(31,55),(43,34),(63,42)],[(33,56),(40,68),(60,60)],-1),
([(91,59),(93,50),(105,46),(106,58),(101,76),(94,74)],[(92,62),(98,43),(105,53)],[(92,63),(97,73),(103,62)],1)])}


def eyelid(bg,key,x,y,w,angle,amount):
    if amount<.08 or key not in EYES:return
    use=plate(key)
    center,zones=EYES[key]
    for n,(border,start,end,sign) in enumerate(zones):
        def pt(m):
            u,v=m
            return locate(x,y,w,key,(center[0]+u)/use.width,(center[1]+v)/use.height,angle)
        def curve(anchors,f):
            return tuple(anchors[0][i]*(1-f)**2+anchors[1][i]*2*f*(1-f)+anchors[2][i]*f*f for i in (0,1))
        def lash(f):
            a=curve(start,f);b=curve(end,f)
            return (mix(a[0],b[0],amount),mix(a[1],b[1],amount))
        # With motion on twos, keep only two intermediate exposures.
        d=ImageDraw.Draw(bg,'RGBA')
        shade={'pilot':'#ffb191','writing':'#ffbb93','reading':'#ffbb90','catch':'#ffbe90','courier':'#fcb78c'}[key]
        thickness=(3.45 if key!='courier' else 1.81)*w/use.width
        if amount>.56:
            poly(d,list(map(pt,border)),shade)
        else:
            # Match the rising/falling lash during a half-lidded exposure.
            inc=[pt(lash(i/24)) for i in range(25)]
            upper=[pt((a,b-4)) for a,b in (curve(start,i/24) for i in range(25))]
            poly(d,upper+inc[::-1],shade)
        pts=[pt(lash(i/24)) for i in range(25)]
        line(d,pts,'#381732',thickness)
        line(d,pts[:8] if sign<0 else pts[-8:],'#381732',thickness*1.44)
        for k in range(3):
            f=.074*k if sign<0 else 1-.074*k
            a,b=lash(f)
            v=(.4 if key=='courier' else 1)*(1-k*.14)
            line(d,[pt((a+5*sign*v,b-1)),pt((a+10*sign*v,b-5*v))],'#35152e',thickness*.45)
        if amount>.57:
            line(d,[pt((a,b-10)) for a,b in (curve(start,k/19) for k in range(6,15))],
                 rgba('#a7534b',149),thickness*.29)


def rider(bg,t,x,y,w,bank,throttle=1):
    key='courier'
    def pt(u,v):return locate(x,y,w,key,u/1536,v/1024,bank)
    jet(bg,*pt(159,803),w*throttle,bank,t)
    silk(bg,t,*pt(717,254),w*.39,pi+bank,8,-.28*sin(t*2.5))
    sprite(bg,key,x,y,w,bank)
    wing_light(bg,*pt(1290,758),w*.19,t)
    if w>380:eyelid(bg,key,x,y,w,bank,max(0,1-abs((t*12)%39-27)/1.63))
    d=ImageDraw.Draw(bg,'RGBA')
    for i in range(3):
        q=(t*4+i*.3)%1
        p1=pt(934+24*i,781)
        p2=pt(966+24*i,781)
        line(d,[p1,p2],rgba('#58fff1',115+105*sin(q*tau)),max(1,w*.003))
    # Light cone projects in front of the brass headlamp.
    poly(d,[pt(1345,702),pt(1690,580),pt(1690,892),pt(1340,813)],rgba('#fff597',28))


def aerial(bg,t,x,y,w,alpha=1,light=1,bank=0):
    sprite(bg,'station',x,y,w,bank,alpha,(1-light)*.54)
    px0,py0=locate(x,y,w,'station',.5,.34,bank)
    glow(bg,px0,py0,w*.38,'#ffb959',light*alpha*.3,w*.16)


def beacon(bg,t,x,y,w,power,phase=0,beam=0):
    # Project a rotating Fresnel light cone over the island.
    bx,by=locate(x,y,w,'beacon',.5,.305)
    d=ImageDraw.Draw(bg,'RGBA')
    if power>0 and beam:
        a=t*2.3+phase
        rays=cos(a)
        for j in range(11):
            v=(.21-.017*j)
            poly(d,[(bx,by-w*.089),(bx,by+w*.075),(bx+1590*rays,by+1230*v+60*sin(a)),
                    (bx+1590*rays,by-1230*v+60*sin(a))],rgba('#ffd577',power*beam*13))
    sprite(bg,'beacon',x,y,w,0,1,.16*(1-power))
    if power>0:
        glow(bg,bx,by,w*.51,'#ff9b43',min(1,power*.97))
        disk(d,bx,by,w*.105,rgba('#fff5ae',power*149),w*.129)
        glow(bg,bx,by,w*.27,'#fff7b6',min(1,power))
        glow(bg,bx,by,w*.99,'#ffe5ac',min(1,power*.68),w*.034)
        star(d,bx,by,w*.147,rgba('#fffce2',power*245),.14)
        if beam:glow(bg,bx,by,700,'#fff1b7',max(0,sin(t*2.3+phase))**6*beam*.81)
    return bx,by


def liner(bg,t,x,y,w,a=.0,scale=1):
    for v in (.548,.681):
        px0,py0=locate(x,y,w,'liner',.045,v,a)
        jet(bg,px0,py0,w*.8*scale,a,t)
    sprite(bg,'liner',x,y,w,a)
    for u,v,size in [(.918,.58,.15),(.858,.576,.08),(.811,.064,.05),(.222,.214,.046)]:
        p=locate(x,y,w,'liner',u,v,a)
        glow(bg,*p,w*size,'#ffad4b',.66+.16*sin(8*t+v*40))
    return locate(x,y,w,'liner',.515,.388,a)


def gate(bg,t,x,y,r,bank=0,turn=.0):
    """A steel approach ring built from two projected circular rails and 48 real segments."""
    if r<25 or r>2450:return
    g=ImageDraw.Draw(bg,'RGBA')
    def p(h,a):
        u,v=h*cos(a)*cos(turn),h*sin(a)
        z=1+.16*sin(turn)*cos(a)
        return x+(u*cos(bank)-v*sin(bank))/z,y+(v*cos(bank)+u*sin(bank))/z
    for i in range(48):
        a=i*tau/48;b=(i+1)*tau/48
        mid=(a+b)/2
        hot=sin(mid)<-.1
        rim=['#e4ac94','#9a81bb','#524367'] if hot else ['#ad8bc3','#665383','#403353']
        for j,(u,v) in enumerate(((1.1,1.077),(1.077,1.021),(1.021,1.))):
            pts=[p(u*r,a),p(u*r,b),p(v*r,b),p(v*r,a)]
            poly(g,pts,rim[j])
            if j==1:line(g,pts[:2],INK,max(1,r*.004))
        line(g,[p(1.1*r,a),p(r,a)],INK,max(.6,r*.0028))
        if i%3==0:
            for u in (1.018,1.085):disk(g,*p(u*r,mid),r*.006,INK)
        if i%4==0:
            poly(g,[p(r*.993,a),p(r*.993,b),p(r*.968,b),p(r*.968,a)],INK)
            line(g,[p(r*.98,a+.019),p(r*.98,b-.019)],'#aefaf4' if i%8 else '#ffaa49',r*.012)
            glow(bg,*p(r*.98,mid),r*.095,'#55f7f6' if i%8 else '#ffc365',.38+.05*sin(4*t))


def time_ring(bg,t,x,y,r,alpha=1,sense=-1):
    g=ImageDraw.Draw(bg,'RGBA')
    def v(a,k=1):return x+cos(a)*r*k,y+sin(a)*r*k
    c=rgba('#ffd994',219*alpha)
    for k in (1.04,1,.91,.899):
        disk(g,x,y,r*k,None,edge=rgba('#f3cb92',alpha*161),w=2 if k!=.899 else .7)
    for i in range(60):
        a=i*tau/60+sense*t*.213
        line(g,[v(a,.985),v(a,.916 if i%5==0 else .954)],c,2.8 if i%5==0 else 1.2)
        if i%5==0:
            u,vv=v(a,1.04)
            star(g,u,vv,7,c)
    for n in (0,1):
        a=sense*t*(1.3+n*2.7)+n*1.51
        line(g,[v(a,-.17),v(a,.73 if n else .55)],rgba('#ffe4af',185*alpha),3+n*1.8)
        star(g,*v(a,.73 if n else .55),9,c)
    disk(g,x,y,11,rgba('#58446a',alpha*255),edge=c,w=2)
    for i in range(4):
        u,vv=v(sense*t*1.91+i*pi*.5,1.01)
        glow(bg,u,vv,52,'#ffa555',alpha*.69)


def packet(bg,t,cx,cy,w,roll,yaw,pitch,flap=0):
    """A rigid correspondence envelope built from four folded faces in 3D."""
    def pt(x,y,z=0):
        xx=x*cos(yaw)+z*sin(yaw)
        zz=z*cos(yaw)-x*sin(yaw)
        yy=y*cos(pitch)-zz*sin(pitch)
        z1=y*sin(pitch)+zz*cos(pitch)
        k=w/(1+z1*.39)
        return cx+k*(xx*cos(roll)-yy*sin(roll)),cy+k*(yy*cos(roll)+xx*sin(roll))
    d=ImageDraw.Draw(bg,'RGBA')
    def face(p,col,th=1.):
        v=[pt(*z) for z in p];poly(d,v,col);line(d,v+[v[0]],'#59354a',max(.9,w*.005*th))
    a,b,c,e=(-.5,-.311),(.5,-.311),(.5,.311),(-.5,.311)
    if cos(yaw)*cos(pitch)<0:
        face([a,b,c,e],'#ffe2b0')
        for j in range(20):
            h=-.494+j*.049
            for k in (-1,1):
                line(d,[pt(h,k*.299),pt(h+.026,k*.28)],('#bb4f39','#554a65')[j%2],w*.011)
        for j in range(4):
            line(d,[pt(.331,.007+j*.06),pt(-.087,.007+j*.06)],'#a56d51',w*.0065)
        face([(-.44,-.243),(-.23,-.243),(-.23,-.025),(-.44,-.025)],'#915666')
        for j in (1,.79):
            ring=[pt(-.24+.155*j*cos(i*tau/48),-.061+.155*j*sin(i*tau/48)) for i in range(49)]
            line(d,ring,'#b44531',w*.006)
        for j in range(3):
            line(d,[pt(-.196+.014*i,.098+.043*j+.011*sin(i*.46+j)) for i in range(44)],'#ac4937',w*.006)
        poly(d,[pt(-.33+cos(j*pi/4)*(.087 if not j%2 else .028),-.14+sin(j*pi/4)*(.087 if not j%2 else .028)) for j in range(8)],'#ffd587')
        for k in (-1,1):
            for j in range(3):
                line(d,[pt(.169+k*.048,-.164+.018*j),pt(.169+k*(.149-.023*j),-.184+.018*j)],'#895151',w*.008)
        poly(d,[pt(.17+cos(j*pi/4)*(.055 if not j%2 else .017),-.145+sin(j*pi/4)*(.06 if not j%2 else .018)) for j in range(8)],'#a54136')
        return
    face([a,b,c,e],'#ffe4b3')
    face([a,(-.05,.026),e],'#ffe6c6')
    face([b,(.046,.026),c],'#f6c394')
    face([e,(0,-.043),c],'#ffdcad')
    for i in range(19):
        x=-.488+i*.052
        line(d,[pt(x,.302),pt(x+.017,.284)],'#b65245' if i%2 else '#554f82',max(.7,w*.009))
    def lid(x,y):
        return (x,-.311+(y+.311)*cos(flap),-(y+.311)*sin(flap))
    face([a,lid(-.03,.07),lid(.034,.07),b],'#fff0ce')
    line(d,[pt(*lid(-.454,-.304)),pt(*lid(-.002,.043)),pt(*lid(.453,-.304))],'#d19168',max(.9,w*.003))
    # Wax rosette and a four-pointed postal star attached to the flap.
    for scale,col in [(1,'#782139'),(.92,'#cf4125'),(.79,'#fa7640'),(.705,'#ad2c28')]:
        ring=[]
        for j in range(48):
            u=j*tau/48;r=.088*scale*(1+.045*sin(u*9))
            ring.append(pt(*lid(r*cos(u),.022+r*sin(u))))
        poly(d,ring,col)
    poly(d,[pt(*lid(dx,.022+dy)) for dx,dy in [(0,-.05),(.01,-.012),(.045,0),(.01,.012),
                 (0,.048),(-.012,.012),(-.045,0),(-.012,-.01)]],'#ffbc67')


@lru_cache(maxsize=1)
def paper():
    w,h=px(884),px(474)
    y,x=np.mgrid[0:h,0:w]
    R=np.random.default_rng(14)
    g=((y/h-.45)*-9+(x/w-.5)*6+R.normal(0,3,(h,w))).astype('int16')
    sheet=Image.fromarray(np.clip(np.array([250,230,190],dtype='int16')+g[:,:,None],0,255).astype('uint8'))
    d=ImageDraw.Draw(sheet,'RGBA')
    for q in (9,16):
        rect(d,q,q,884-2*q,474-2*q,None,'#b7805b',2 if q==9 else .7,3)
    for j in range(6):
        line(d,[(61,144+44*j),(820,144+44*j)],rgba('#9c765f',70),.9)
    for j in range(26):
        x=28+j*32.65
        for y in (4,470):
            line(d,[(x,y-3),(x+9,y+3)],rgba(('#963f38','#56567a')[j%2],180),3.2)
    for i in range(900):
        u,v=R.integers(0,w),R.integers(0,h)
        d.line([(u,v),(u+R.uniform(1,8),v-1)],fill=(125,86,68,33))
    # Postal wing emblem.
    for sx in (1,-1):
        for j in range(3):
            line(d,[(442+sx*20,51+j*6),(442+sx*(51-j*8),46+j*6)],'#985335',3)
    star(d,442,54,18,'#a94334')
    label(d,442,94,'星  轨  邮  局',22,'#905235','serif')
    label(d,61,54,'07',28,'#a44939','ital','lm')
    label(d,817,54,'空  邮',18,'#a44939','serif','rm')
    label(d,69,399,'投递至    06.17    23:59',23,'#5a4563','serif','lm')
    return sheet.convert('RGBA')


def desk(bg,t,ending=False):
    # Independently drawn flyaway mail, date wheel and the letter in its jig.
    im=scale_cel('room',px(1550))
    composite(bg,im,px(-147+25*sin(.31*t)),px(-89))
    tint(bg,'#311939',.17 if ending else .32)
    glow(bg,209,317,295,'#ffab4e',.34+.05*sin(2*t))
    dust(bg,t,14,-.2,71,3,.59)
    if ending:
        u=t-62.75
        write=clamp((u-.03)/1.28)
        stamp=ease(1.61,1.67,u)
    else:
        u=t-6.25
        write=1;stamp=1
    page=paper().copy()
    d=ImageDraw.Draw(page,'RGBA')
    label(d,77,163,'给昨晚的我',35,'#483142','serif','lm')
    phrase='别让最后一盏灯熄灭。'
    n=len(phrase)
    for i,c in enumerate(phrase):
        progress=clamp(write*n-i)
        if progress:
            label(d,124+i*65,250+2*sin(i*5),c,55,rgba('#3c2641',255*min(1,progress*4)),'title')
    if write>=1:
        label(d,648,330,'林  遥',31,'#56394a','serif')
        line(d,[(576,331),(602,331)],'#5f4052',2)
    if stamp>0:
        col=rgba('#a3382c',226*stamp)
        for r in (0,4):rect(d,564+r,365+r,248-2*r,60-2*r,None,col,2.2,7)
        label(d,688,394,'寄出  06.18  00:03',23,col,'text')
    wobble=(1-ease(0,.65,u)) if not ending else 0
    x=640+24*sin(t*.81);y=344+260*wobble+6*sin(t*1.32)
    if ending:
        y+=13*damp((u-1.65)*2)
        y-=830*ease(3.20,3.54,u)
    angle=-.063+.016*sin(.87*t)+.12*wobble
    shadow=Image.new('RGBA',page.size,(47,17,22,119))
    sprite(bg,'',x+16,y+19,1.2,angle,cel=shadow)
    sprite(bg,'',x,y,1.2,angle,cel=page)
    if ending and u<1.53:
        # Register the fountain pen by its metal tip in the rotating paper plane.
        exit_=ease(1.25,1.53,u)
        tx=-335+write*n*65+6*sin(write*88)+461*exit_
        ty=17+14*sin(write*71)+6*cos(write*184)-148*exit_
        tip=(x+tx*cos(angle)-ty*sin(angle),y+tx*sin(angle)+ty*cos(angle))
        sprite(bg,'pen',*tip,1144,.213+.055*sin(write*32)+.06*exit_,pivot=(.052,.973))
    if ending and 1.33<u<2.09:
        impact=ease(1.35,1.67,u)*(1-ease(1.69,2.07,u))
        j=454+452*(1-impact)
        g=ImageDraw.Draw(bg,'RGBA')
        rect(g,x+106,j,287,74,'#60425b',INK,5,12)
        rect(g,x+115,j+7,269,52,'#edab57',INK,3,6)
        rect(g,x+154,j+42,191,180,'#815043',INK,6,29)
        rect(g,x+177,j+54,145,163,'#b46e43',INK,3,16)


def handoff(t,outgoing=False):
    u=(t-66.25)/2.75 if outgoing else t/3.25
    travel=1-u if outgoing else u
    bg=sky(t,.6+.03*u)
    city(bg,t,26-58*u,646,1675,.99)
    tint(bg,'#433066',.08)
    vx=565+155*u;vy=311-45*sin(u*pi)
    time_ring(bg,t,vx,vy,184+66*travel,.9,1 if outgoing else -1)
    # Sparkling, slightly eccentric nested orbits.
    d=ImageDraw.Draw(bg,'RGBA')
    for i in range(3):
        a=t*.37+i*.25-.66
        pts=[]
        for j in range(140):
            q=j/140*tau
            x=365*cos(q);y=70*sin(q)
            pts.append((vx+x*cos(a)-y*sin(a),vy+x*sin(a)+y*cos(a)))
        line(d,pts,rgba('#fbe8d3',139),1.3)
        star(d,*pts[int((t*41+32*i)%140)],11,'#fff4b4')
    R=random.Random(90)
    for i in range(168):
        rad=R.uniform(90,352);a=R.random()*tau+t*R.uniform(.35,1.4)*(-1 if outgoing else 1)
        x=vx+rad*cos(a);y=vy+.82*rad*sin(a)
        star(d,x,y,R.uniform(1,5),rgba('#ffdfa8',180+75*cos(t*1.3+i)))
    q=smooth(travel)
    x=vx-146*sin(q*tau)+31*sin(3*t)
    y=vy+109*sin(q*6.4)+34+22*cos(t)
    w=36+443*(q**.72)
    glow(bg,x,y,158,'#ff9d43',.38)
    packet(bg,t,x,y,w,-.27+.37*cos(7*u),(1-q)*tau*1.25,.25*sin(7*u),0)
    dust(bg,t,30,.14,70)
    if outgoing:
        glow(bg,vx,vy,260,'#ffe0ab',ease(.69,.92,u))
        tint(bg,'#ffebca',ease(.86,1,u)*.89)
    else:
        tint(bg,'#ffe4bf',(1-ease(.0,.12,u))*.77)
    return bg


def portrait(key,t,u):
    k=key
    if k=='reading':
        bg=canvas()
        im=scale_cel('room',px(1440));composite(bg,im,px(-80+17*sin(t*1.15)),px(-56))
        tint(bg,INK,.16)
        x=673-75*smooth(u);w=784+136*smooth(u)
        y=452+8*cos(u*pi*2)-12*ease(0,.26,u)
        bank=.058-.061*ease(.04,.57,u)
        silk(bg,t,*locate(x,y,w,k,.356,.455,bank),258,2.83,3.43,.18,.35)
        sprite(bg,k,x,y,w,bank)
        eyelid(bg,k,x,y,w,bank,1-ease(.005,.053,abs(u-.36)))
        glow(bg,191,373,374,'#ffb357',.39+.07*sin(t*5))
        # Wide till-clock on the work surface.
        d=ImageDraw.Draw(bg,'RGBA')
        rect(d,58,546,283,68,'#3c2642','#251633',4,8)
        rect(d,66,552,267,54,'#231b39','#be886b',2,6)
        label(d,199,578,'06.17  23:59',28,'#ffb865','num')
        for px0 in (79,319):disk(d,px0,579,3,'#fff0ae')
    elif k=='pilot':
        bg=sky(t,.23+.48*u,ease(.12,.97,u)*.86)
        city(bg,t,332-667*u,572,2250,1-ease(.08,.94,u))
        dust(bg,t,2800,.09,230)
        w=1380+75*smooth(u);x=535+82*smooth(u);y=432+11*sin(14*u)
        bank=-.045+.062*sin(u*tau*1.18)+.013*sin(t*17)
        silk(bg,t,*locate(x,y,w,k,.316,.46,bank),610,3.32,11.4)
        sprite(bg,k,x,y,w,bank)
        eyelid(bg,k,x,y,w,bank,1-ease(.009,.057,abs(u-.41)))
        wing_light(bg,*locate(x,y,w,k,.717,.141,bank),115*exp(-((u-.61)/.109)**2),t,'#93ffff')
        bolt(bg,t,23.24,1099)
        dust(bg,t,2480,.1,24,0,.49,93)
    elif k=='resolve':
        bg=sky(t,.72,.91)
        bolt(bg,t,37.72,864,99)
        dust(bg,t,690,.31,156)
        im=plate(k)
        w=847+89*smooth(u)
        y=434+24*cos(u*4)
        x=592+73*u
        bank=-.073+.057*smooth(u)
        silk(bg,t,*locate(x,y,w,k,.321,.574,bank),438,3.16,10,.35)
        sprite(bg,k,x,y,w,bank)
        glow(bg,*locate(x,y,w,k,.305,.719,bank),221,'#79fff5',.38+.18*max(0,sin(t*5)))
        wing_light(bg,*locate(x,y,w,k,.573,.075,bank),89*exp(-((u-.66)/.091)**2),t,'#fff5bc')
        dust(bg,t,1060,.45,47,0,.61)
    elif k=='catch':
        bg=sky(t,.4,1-ease(0,.89,u))
        city(bg,t,20-112*u,530,1711,.6+.38*u)
        glow(bg,1040,274,366,'#ffd285',.5)
        d=ImageDraw.Draw(bg,'RGBA')
        for j in range(4):
            a=515+j*41
            line(d,[(-5,a+18),(1282,a-86)],INK,14)
            line(d,[(-5,a+13),(1282,a-91)],'#d5a585',4.7)
        x=652-52*smooth(u);y=495-39*ease(.05,.5,u)+6*sin(t*2)
        w=913+46*smooth(u)
        a=-.064+.05*smooth(u)
        sprite(bg,k,x,y,w,a)
        eyelid(bg,k,x,y,w,a,1-ease(.016,.064,abs(u-.4)))
        for u0,v in ((.584,.328),(.724,.299)):
            tx,ty=locate(x,y,w,k,u0,v,a)
            glow(bg,tx,ty,39,'#ffe6be',.48+.33*sin(t*4))
            star(d,tx,ty,4+2*sin(t*5),'#fffcd4')
        dust(bg,t,84,.47,77,41,.73)
    else:
        bg=canvas()
        im=scale_cel('room',px(1410));composite(bg,im,px(-90+12*sin(t)),px(-57))
        x,y,w=645+12*sin(t),339+4*sin(t*3),685+42*u
        bank=.019*sin(t*1.95)
        sprite(bg,k,x,y,w,bank)
        eyelid(bg,k,x,y,w,bank,1-ease(.009,.049,abs(u-.31)))
        glow(bg,180,360,340,'#ffb353',.51+.061*sin(t*3.1))
        tip=locate(x,y,w,k,.385,.945,bank)
        d=ImageDraw.Draw(bg,'RGBA')
        trace=[(tip[0]+f*3.3,tip[1]+5*sin(f*4-t*12)) for f in range(-10,1)]
        line(d,trace,INK,1.6)
        label(d,174,607,'06.18  00:03',26,'#ffe4ab','num','mm',2)
    return bg


def status_screen(bg,t,active):
    d=ImageDraw.Draw(bg,'RGBA')
    x=337+8*sin(t*2.3);y=343+5*sin(t*1.6)
    rect(d,x-236,y-129,471,251,'#422b47',INK,6,28)
    rect(d,x-227,y-117,454,228,'#89637d','#b9a0ae',4,22)
    rect(d,x-214,y-100,428,198,'#141737','#2b1a38',4,13)
    for j in (-1,1):
        for i in (-1,1):
            disk(d,x+i*211,y+j*101,6.6,'#d4986f',edge=INK,w=2.5)
            line(d,[(x+i*211-3,y+j*101+3),(x+i*211+3,y+j*101-3)],INK,2)
    col='#80ffe7' if active else '#ff9565'
    label(d,x,y-54,'航 标 电 源',27,col)
    rect(d,x-155,y-18,209,65,None,col,4,7)
    rect(d,x+55,y,7,26,col)
    if active:rect(d,x-149,y-12,197*active,53,col)
    label(d,x+120,y+11,'100%' if active else '0%',42,col,'num')
    for j in range(22):line(d,[(x-215,y-88+j*8),(x+211,y-88+j*8)],rgba('#8980af',25),1)
    if not active and sin(t*10)>.03:glow(bg,x,y,260,'#ff4a28',.19)



def wake(bg,x,y,t,energy=1):
    # Radio distress pulse, cast as concentric rotating hot segments.
    d=ImageDraw.Draw(bg,'RGBA')
    for p in range(4):
        h=(t*1.3+p*.25)%1
        r=7+101*h
        for st,en in ((-2.48,-.8),(-.66,-.34)):
            pts=[(x+r*cos(a),y+r*sin(a)) for a in np.linspace(st,en,21)]
            line(d,pts,rgba('#ffd495',energy*240*(1-h)),3.5)
    glow(bg,x,y,64,'#ff6d36',energy*(.52+.4*sin(t*16)))


def outage(t,u):
    bg=sky(t,.33+.31*u,ease(.03,.95,u),.06)
    city(bg,t,106-256*u,555,1750,.84*(1-ease(.0,.8,u)))
    bolt(bg,t,10.99,184)
    bolt(bg,t,12.58,742,334)
    for j,(cx,cy,w,cut) in enumerate([(245,294,194,11.05),(610,351,297,11.91),(1037,421,473,12.73)]):
        x=cx+(1.3+j)*(65-129*u)
        y=cy+15*sin(t*1.61+j*3)
        on=(1-ease(cut-.02,cut+.09,t))+.41*exp(-abs(t-cut-.21)*25)
        lamp=beacon(bg,t,x,y,w,on,j*3.3,.83)
        spark_shower(bg,t-cut,lamp,.42,j+33,53)
    tint(bg,'#17183e',.21*ease(.39,.93,u))
    dust(bg,t,460,.25,118,118)
    return bg


def distress(t,u):
    bg=sky(t,.28+.38*u,1,.1*sin(u*pi))
    bolt(bg,t,14.18,747,812)
    bolt(bg,t,16.57,111,9)
    beacon(bg,t,1192-188*u,323,231,0)
    dust(bg,t,1020,.48,107,150)
    x,y,w=212+669*u+91*sin(u*pi),353+79*sin(u*6.57)-37*u,550+557*smooth(u)
    a=.18*cos(u*7.61)-.07
    liner(bg,t,x,y,w,a,.53)
    wake(bg,*locate(x,y,w,'liner',.819,.093,a),t)
    # The rescue lamp can already be seen through a tiny window.
    tx,ty=locate(x,y,w,'liner',.614,.521,a)
    r=w*.018
    glow(bg,tx,ty,r*3.65,'#ffbf46',.56+.34*cos(t*7.6))
    star(ImageDraw.Draw(bg,'RGBA'),tx,ty,r,'#fff1a4')
    dust(bg,t,1840,.41,96,111,.57,120)
    return bg


def departure(t,u):
    bg=sky(t,.22+.37*u,0,.075*sin(u*tau))
    city(bg,t,298-610*u,505+76*sin(u*pi),1958)
    for j in range(3):
        w=188+31*(j%2)
        aerial(bg,t,318+j*751-u*1146,211+115*cos(j*4.2+t*.86),w,.96)
    # Acceleration, bank and engine thrust are coupled to the same path.
    lead=ease(-.11,.38,u)
    fly=ease(.75,1.06,u)
    x=-321+899*lead+120*u+1007*fly
    y=540-201*lead-105*fly+20*sin(2.5*t)
    a=-.058-.166*sin(u*2*pi)-.32*fly+.036*cos(5.7*t)
    w=675+100*smooth(u)
    dust(bg,t,601,.067,81,0,.69)
    rider(bg,t,x,y,w,a,.87+.58*fly)
    dust(bg,t,1875,.071,48,0,.55,105)
    # A near station sweeps low in front of the commuter lane.
    for j in range(2):
        sx=366+j*3551-u*3985
        if -524<sx<1783:aerial(bg,t,sx,827+40*cos(u*5),725,.97,.87)
    return bg


def tunnel(t,u):
    bg=sky(t,.33+.31*u,.71+.29*ease(.08,.64,u))
    cx=672+114*sin(u*tau)
    cy=280+31*sin(u*5)
    bolt(bg,t,24.51,180,333)
    bolt(bg,t,26.64,686,93)
    beacon(bg,t,cx,cy+17,56+58*u,.59+.21*sin(t*11),1,.26)
    # At constant speed, spacing in depth projects to reciprocal spacing.
    for j in reversed(range(7)):
        z=.97+j*1.55-u*6.38
        if z>.19:
            r=383/z
            gate(bg,t,cx+38*sin(j*1.72)*r/300,cy+19*cos(j)*r/300,r,
                 .08*cos(u*tau)+.033*j,.34*sin(j*1.71+u))
    d=ImageDraw.Draw(bg,'RGBA')
    R=random.Random(215)
    for n in range(220):
        a=R.random()*tau
        p=.15+((R.random()+.83*t)%1)**2
        r=p*853
        line(d,[(cx+h*cos(a),cy+h*.68*sin(a)) for h in (r,r*(1+.08*p))],
             rgba('#d6cdff',min(176,r*.32)),.8+1.2*p)
    bank=.24*cos(t*3.2)
    x=cx+193*sin(t*2.13)+19
    y=478+31*sin(t*5.61)-38*u
    w=444-126*smooth(u)+36*sin(3.43*t)
    sprite(bg,'rear',x,y,w,bank)
    p=locate(x,y,w,'rear',.496,.736,bank)
    glow(bg,*p,w*.34,'#ff852f',.81+.099*sin(t*37))
    glow(bg,*p,w*.24,'#fff5b4',.95)
    glow(bg,*p,w*.56,'#fff8be',.8,w*.026)
    silk(bg,t,*locate(x,y,w,'rear',.50,.211,bank),w*.58,2.52+bank,9.81,-1.21)
    return bg


def arrival(t,u):
    bg=sky(t,.39+.34*u,.99)
    bolt(bg,t,28.81,676,87)
    dust(bg,t,733,.11,172)
    w=267+388*u
    x=1130-243*u
    y=299+116*u+11*sin(t*1.56)
    life=(.79+.16*sin(t*26))*(1-ease(29.33,29.46,t))+.58*exp(-abs(t-29.76)*16)
    p=beacon(bg,t,x,y,w,life,1.7,.9)
    spark_shower(bg,t-29.41,p,.81,278)
    power=ease(.04,.89,u)
    rider(bg,t,-138+728*power,494-151*power+43*sin(u*4.7),348+171*power,
          -.23*cos(4*u)-.018,.94-.54*power)
    dust(bg,t,1318,.38,83,52,.64,39)
    return bg


def power_bay(t,u,part):
    bg=canvas()
    mount=part==14
    extract=part==10
    w=(1611 if mount else 1492) if part!=9 else 1313
    x=619+13*sin(t*3) if part!=9 else 660-22*u
    y=372+6*sin(t*4.4)
    hit=ease(.34,.52,u) if mount else 0.
    if mount:
        x+=31*damp((u-.52)*4.6)
        y+=16*damp((u-.529)*3.02)
    sprite(bg,'batterybay',x,y,w)
    sx,sy=locate(x,y,w,'batterybay',.625,.483)
    if extract:
        tint(bg,'#7266a8',.11)
    if part==9:
        status_screen(bg,t,0)
        wake(bg,sx,sy,t,.82)
        for j,c in enumerate(('#fe8849','#ffce6f')):
            p=locate(x,y,w,'batterybay',.779,.057+j*.068)
            glow(bg,*p,57,c,.55+.39*cos(t*11+j*pi))
        dust(bg,t,21,0,58,18,.66)
        return bg
    if extract:
        unlock=ease(.09,.22,u)
        travel=ease(.16,.67,u)
        retract=ease(.73,1.08,u)
        tipx=sx+104-309*travel-788*retract
        tipy=sy+8-39*travel-302*retract
        angle=.028-.096*unlock-.17*travel-.3*retract
        size=1050+222*travel
        glow(bg,sx,sy,372,'#b3fff9',.43*(1-travel))
        spark_shower(bg,t-34.99,(sx,sy),.43,289,33)
    else:
        enter=ease(-.13,.38,u)
        tipx=sx-967*(1-enter)+104*hit-68*(1-hit)
        tipy=sy+192*(1-enter)+4-16*sin(u*pi*2)*(1-hit)
        angle=-.42+.446*enter-.035*hit
        size=1170
    pivot=(.968,.458)
    sprite(bg,'battery',tipx,tipy,size,angle,pivot=pivot)
    p=locate(tipx,tipy,size,'battery',.69,.446,angle,pivot)
    glow(bg,*p,244,'#7dffe9',.37+.099*sin(12*t))
    if mount:
        age=t-43.63
        spark_shower(bg,age,(sx+14,sy),1.26,833,141)
        if age>=0:
            d=ImageDraw.Draw(bg,'RGBA')
            for j in range(4):
                k=clamp(age*1.63-.19*j)
                disk(d,sx,sy,125+k*295,None,(147+k*183),rgba('#adfff6',192*(1-k)),6-5*k)
            glow(bg,sx,sy,591,'#55fff0',.92*ease(.03,.41,age))
            glow(bg,sx,sy,363,'#f9ffb8',.71*ease(.19,.81,age))
            tint(bg,'#fff7d8',.92*ease(.44,1.11,age))
    return bg



def takeoff(t):
    # Separate anticipation, extension and full leap drawings. Last toe stays fixed
    # on the saddle until the compression ends. The bike coasts and falls away.
    s=t-39.5
    u=clamp((s-1)/2.)
    bg=sky(t,.25+.49*s/3,.99,.01+.12*sin(s))
    dust(bg,t,609,.33,114,12)
    bolt(bg,t,40.03,709,61)
    cx=1701-678*smooth(u)
    cy=379+163*u
    w=616+246*smooth(u)
    if s>.79:
        beacon(bg,t,cx,cy,w,0.)
        socket=(cx-w*.107,cy-w*.287)
        # The low-voltage service hatch on the left side of the lens housing.
        d=ImageDraw.Draw(bg,'RGBA')
        for rad,col in ((34,INK),(29,'#c28056'),(24,'#37233d')):
            disk(d,*socket,rad,col)
        for dy in (-7,7):disk(d,socket[0]+7,socket[1]+dy,3.9,GOLD)
        glow(bg,*socket,53,'#ff5e31',.49+.26*sin(t*8))
    pan=175*ease(.66,1.59,s)
    bx=512+106*s-pan*1.78-284*ease(1.15,2.73,s)
    by=707-57*s+67*ease(.29,.91,s)+423*max(0,s-1)**2
    bw=922-303*ease(.61,1.74,s)
    ba=.031+.046*sin(t*3)+.54*ease(.97,1.83,s)
    if by<1137:sprite(bg,'scooter',bx,by,bw,ba)
    px0,py0=locate(bx,by,bw,'scooter',.427,.408,ba)
    if s<.83:
        k='charge';v=636-91*ease(.43,1.21,s)
        # Align the two boot soles to the cockpit cover.
        pivot=(.445,.978)
        x=px0-10+32*s;y=py0-6
        a=ba+.043*sin(s*pi)
        knot=(.506,.292);cell=(.657,.47)
    elif s<1.18:
        k='spring';v=664-83*ease(.84,1.27,s);pivot=(.166,.978)
        x=px0-128+69*(s-.85)+343*max(0,s-.99)
        y=py0-7-572*max(0,s-.99)
        a=ba-.021
        knot=(.566,.264);cell=(.824,.15)
    else:
        k='jump';pivot=(.5,.5)
        v=592+64*ease(.3,.88,u)
        x=524+117*u
        y=368-327*u+396*u*u
        a=-.111+.289*u
        knot=(.54,.275);cell=(.913,.089)
        tx,ty=locate(x,y,v,k,*cell,a,pivot)
        x+=(socket[0]-tx)*ease(.79,1.01,u)
        y+=(socket[1]-ty)*ease(.79,1.01,u)
    silk(bg,t,*locate(x,y,v,k,*knot,a,pivot),.47*v,pi+a,10,-.41+.7*u)
    sprite(bg,k,x,y,v,a,pivot=pivot)
    cx0,cy0=locate(x,y,v,k,*cell,a,pivot)
    wing_light(bg,cx0,cy0,94,t,TEAL)
    if 40.45<t<41.28:spark_shower(bg,t-40.45,(px0-35,py0-33),.42,739,31)
    dust(bg,t,1514,.21,59,62,.52,28)
    return bg


def awaken(t,u):
    q=smooth(u)
    bg=sky(t,.32+.11*u,1-.83*ease(.05,.96,u),.076)
    city(bg,t,121-151*u,548,1760,.74*ease(.22,.94,u))
    for j in (0,1):
        beacon(bg,t,171+310*j-114*u,326-162*j,127+86*j,
               ease(.42-j*.12,.65-j*.12,u),1.3*j,.7)
    x,y,w=743+190*q,421-123*q,735-331*q
    p=beacon(bg,t,x,y,w,ease(-.04,.118,u),-t*2.3+2.07+3.54*u,1.)
    g=ImageDraw.Draw(bg,'RGBA')
    for j in range(3):
        r=clamp((u-.02-.087*j)*2.08)
        if r>0:disk(g,*p,r*1352+52,None,332*r+98,rgba('#ffecbb',223*(1-r)),max(1,6-6*r))
    wing_light(bg,*p,416+83*sin(u*22),t,'#ffdf70')
    if u>.23:
        liner(bg,t,-461+1190*ease(.2,1.38,u),503+47*sin(u*5),624+129*u,-.21+.08*sin(t*2.4))
    dust(bg,t,380,-.17,120,12,.84)
    tint(bg,'#fff2d0',.9*(1-ease(0,.22,u)))
    return bg


def dropping(bg,t,k,x,y,w,a,direction=-1.79):
    knot=(.207,.516) if k=='tumble' else (.208,.428)
    p=locate(x,y,w,k,*knot,a)
    silk(bg,t,*p,w*.37,direction+.28*sin(t*3.09),9.2,.063,-.08)
    sprite(bg,k,x,y,w,a)


def lost(t,u):
    bg=sky(t,.449+.184*u,.44+.29*sin(u*pi),-.24+.55*smooth(u))
    dust(bg,t,902,-1.53,154,-75,.8)
    if u<.57:
        # A lit tower races upwards relative to the falling courier.
        beacon(bg,t,974-237*u,94-1467*u,511,.98,2.78,.92)
    a=-.544+.75*smooth(u)-.18*sin(u*pi*2)
    w=628+275*sin(u*pi)-157*u
    x=555+149*sin(pi*u)+92*u
    y=186+281*u+334*ease(.77,1.08,u)
    dropping(bg,t,'fall',x,y,w,a)
    glow(bg,1135,-5,664,'#ffcb62',.69-.49*u)
    dust(bg,t,1760,-1.42,66,-68,.65,218)
    return bg


def net(bg,t,x,y,span,depth,half):
    """A load-bearing net. Edges stay attached, deflection vanishes at the rim.
    The two passes let a character occlude the back but sit behind the front."""
    g=ImageDraw.Draw(bg,'RGBA')
    def pt(a,b):
        z=depth*max(0,1-a*a)*max(0,1-b*b)
        return x+span*a*(.98+.12*b)+span*b*.135,y+31*b+z
    def cord(pts,bold=0,edge=False):
        width=1.91+bold*2.36
        line(g,pts,'#402144',width+2.25)
        line(g,pts,'#ffbd67' if edge else '#ffdf9d',width)
    for j in range(-4,5):
        b=j/4
        if (b>0)!=half:continue
        cord([pt(a/22,b) for a in range(-22,23)],int(abs(j)==4),abs(j)==4)
    for j in range(-10,11):
        a=j/10
        cord([pt(a,b/10) for b in (range(0,11) if half else range(-10,1))],int(abs(j)==10),abs(j)==10)
    sign=1 if half else -1
    for a in (-1,1):
        p=pt(a,sign)
        foot=x+span*(a*.83+.18*sign),y+135+31*sign
        line(g,[foot,p],INK,14)
        line(g,[foot,p],'#ae6972',9)
        line(g,[foot,p],'#d8ab92',3)
        disk(g,*p,7,'#f7b34e',edge=INK,w=2)
        glow(bg,*p,53,'#ff8521',.49+.34*sin(12*t))


def rescue(t,u):
    f=t-50.5
    bg=sky(t,.714-.226*u,.89-.79*ease(.09,1,u),.15)
    city(bg,t,-12-192*u,574-19*u,1736,.51+.39*u)
    dust(bg,t,535,-.5,130,0,.63)
    # The edge of the deck travels horizontally until it is under the falling body.
    a=ease(-.21,1.35,f)
    lift=ease(-.12,1.43,f)
    impact=f-1.37
    impulse=0. if impact<0 else 106*exp(-impact*2.86)*sin(impact*10.25)
    fw=1017+244*smooth(u)
    fx=-192+872*a+114*max(0,f-1.4)
    fy=807-304*lift-35*u+impulse*.5
    dx,dy=liner(bg,t,fx,fy,fw,0.,1.27)
    sy=dy-139
    depth=29+26*ease(1.32,1.47,f)+impulse
    span=(181+46*u)*(.27+.73*ease(.15,.87,f))
    net(bg,t,dx,sy,span,depth,False)
    # Impact matches the net centre exactly. Rebound shares the damped spring.
    kt='fall' if f<.977 else 'tumble'
    x=647+31*f if impact<0 else dx
    x=mix(x,dx,ease(.79,1.37,f))
    w=(351-37*ease(0,.89,f)) if kt=='fall' else 234+17*ease(1.24,1.81,f)
    ang=.311-.339*ease(.49,1.37,f)+impulse*.0016
    contact=sy+depth-w*.295
    y=-77+128*f+87*f*f
    y=mix(y,contact,ease(1.18,1.37,f))
    if f<2.83:
        dropping(bg,t,kt,x,y,w,ang,-1.93-ease(.83,2.19,f)*1.48)
    else:
        # Recovery from a tucked landing into a seated pose.
        sprite(bg,'catch',x,sy+depth-12,196,.012,pivot=(.5,.973))
    net(bg,t,dx,sy,span,depth,True)
    spark_shower(bg,impact,(dx,sy+17),.47,19,48)
    dust(bg,t,371,-.1,65,0,.66,98)
    return bg


def inside(t,u):
    bg=canvas()
    w=1362+171*ease(0,1,u)
    x=659-43*u
    y=359+9*sin(t*2.91)
    sprite(bg,'cabin',x,y,w)
    tx,ty=locate(x,y,w,'cabin',.512,.846)
    lift=ease(-.06,.38,u)
    k='boy'
    v=w*.276
    # His palm approaches the sill from behind the metal rim before he rocks
    # forward and presents the star. The sill occludes his lower torso.
    tilt=-.19+.21*lift+.042*sin(t*5.63)+.03*damp((u-.39)*3.)
    yy=ty+103*(1.-lift)+10*damp((u-.37)*3.)
    pivot=(.578,.974)
    sprite(bg,k,tx,yy,v,tilt,pivot=pivot)
    border=scale_cel('cabin',px(w))
    mid=px(y)-border.height//2
    cut=round(border.height*.86)
    composite(bg,border.crop((0,cut,border.width,border.height)),px(x)-border.width//2,mid+cut)
    p=locate(tx,yy,v,k,.439,.189,tilt,pivot)
    pulse=.56+.28*sin(4.7*t)+.075*cos(11*t)
    glow(bg,*p,183,'#ffae2e',pulse)
    glow(bg,*p,309,'#ffe3a1',pulse*.7,7.5)
    q=ImageDraw.Draw(bg,'RGBA')
    star(q,*p,22+11*sin(t*4),'#fff9c9',.16)
    for j in range(3):
        h=-465+2252*u-j*106
        poly(q,[(h,0),(h+77,0),(h-286,H),(h-405,H)],rgba('#d0c6ff',24 if j!=1 else 12))
    for a,b in ((.319,.421),(.625,.585),(.181,.846),(.009,.321)):
        tx,ty=locate(x,y,w,'passengers',a,b)
        star(q,tx,ty,3+3*abs(sin(4*t+a*54)),rgba('#fff1ad',129))
    dust(bg,t,35,-.45,61,-8,.71)
    return bg


def title_card(t,u):
    bg=sky(t,.502+.041*u)
    city(bg,t,79-75*u,595,1733,.92)
    tint(bg,'#26133e',.31)
    d=ImageDraw.Draw(bg,'RGBA')
    liner(bg,t,97+1291*u,554-89*u-19*sin(u*pi),197+56*u,-.046)
    dust(bg,t,28,-.71,84,2,.88)
    for j,v in enumerate('寄往昨天'):
        h=ease(.031*j,.169+.032*j,u)
        x=438+134*j
        y=321-17*h
        label(d,x+2,y+5,v,105,rgba('#392043',193*h),'title','mm',1.4)
        label(d,x,y,v,105,rgba('#fff2cc',255*h),'title','mm',.85,'#f5c376')
    f=ease(.14,.35,u)
    for k in (-1,1):
        line(d,[(640+k*23,394),(640+k*(23+204*f),394)],rgba('#ffdc91',224*f),1.7)
        star(d,640+k*235,394,6.9,rgba('#ffdc91',252*f))
    star(d,640,394,13.7,rgba('#ffeaba',240*f))
    label(d,640,442,'百 变 动 画 屋     ·     淡 紫 星 航',22,rgba('#fff0cd',255*f),'serif','mm',1.)
    tint(bg,'#fff0c9',.83*(1-ease(.0,.158,u)))
    tint(bg,'#150f2e',ease(.88,1.004,u))
    return bg



@lru_cache(maxsize=2)
def vignette(amt):
    y,x=np.mgrid[-1:1:216j,-1:1:384j]
    light=np.clip((x*x+y*y-.52)*.115,0,.18)
    light+=amt*clamp_np((y-.475)*2.05)**1.22
    a=Image.fromarray((light*255).astype('uint8')).resize((px(W),px(H)),Image.Resampling.BILINEAR)
    return a


def clamp_np(arr):return np.clip(arr,0.,1.)


def caption(bg,t):
    for a,b,words in CAPTIONS:
        if not a<=t<b:continue
        h=min(1.,(t-a)*11,(b-t)*11)
        bg.paste('#190f32',(0,0,*bg.size),vignette(.37).point(lambda c:int(c*clamp(h))))
        d=ImageDraw.Draw(bg,'RGBA')
        ink=rgba('#1c122d',214*h)
        label(d,642,646,words,33,ink,'text','mm',2.45,ink)
        label(d,640,642,words,33,rgba('#fff9e7',255*h),'text','mm',1.61,ink)
        return
    bg.paste('#160e2f',(0,0,*bg.size),vignette(0.))


def paint(index,subtitles=True):
    # Use the midpoint of each shutter to evaluate continuous trajectories.
    t=(index+.5)/FPS
    i=next(i for i in range(len(LABELS)) if t<CUTS[i+1])
    u=(t-CUTS[i])/(CUTS[i+1]-CUTS[i])
    if i==0 or i==22:bg=handoff(t,i==22)
    elif i in (1,6,11,19,20):
        bg=portrait({1:'reading',6:'pilot',11:'resolve',19:'catch',20:'writing'}[i],t,u)
    elif i in (2,21):
        bg=canvas()
        desk(bg,t,i==21)
    elif i in (9,10,14):bg=power_bay(t,u,i)
    elif i in (12,13):bg=takeoff(t)
    else:
        bg={3:outage,4:distress,5:departure,7:tunnel,8:arrival,15:awaken,
            16:lost,17:rescue,18:inside,23:title_card}[i](t,u)
    if subtitles:caption(bg,t)
    return bg


def render_one(payload):
    global S
    shot,width,cc,threads,path,crf=payload
    S=width/W
    begin,end=map(lambda h:round(h*FPS), CUTS[shot:shot+2])
    start=time.monotonic()
    path=Path(path)
    out=path.with_suffix('.part.mp4')
    args=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
          '-s',f'{width}x{px(H)}','-r',str(FPS),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
          '-c:v','libx264','-threads',str(threads),'-crf',str(crf),'-preset','fast','-colorspace','bt709',
          '-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart',str(out)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for idx in range(begin,end):
            frame=paint(idx,cc)
            assert frame.mode=='RGB' and frame.size==(width,px(H))
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('failed encoding '+str(path))
    out.replace(path)
    return f'{shot+1:02}  {LABELS[shot]}   {end-begin:3}f    {time.monotonic()-start:.1f}s'


def join(directory,output,track=True):
    parts=[directory/f'{i:02}.mp4' for i in range(1,25)]
    if not all(f.exists() for f in parts):raise ValueError('render missing shots before assembly')
    l=directory/'list.txt'
    l.write_text(''.join(f"file {p.name}\n" for p in parts),encoding='utf-8')
    args=['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','1','-i',str(l)]
    if track:
        mixfile=ROOT/'混音.wav'
        if not mixfile.is_file():mixfile=ROOT/'混音.flac'
        if not mixfile.is_file():raise FileNotFoundError('Provide 72 s mix at '+str(mixfile))
        args+=['-i',str(mixfile),'-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','224k','-ar','48000']
    else:args+=['-an']
    args+=['-c:v','copy','-movflags','+faststart','-metadata','title=寄往昨天 · Yesterday’s Post',
           '-metadata','artist=百变动画屋 · Anime Studio',str(output)]
    subprocess.run(args,check=True)


def main():
    global S
    from concurrent.futures import ProcessPoolExecutor,as_completed
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--width',type=int,default=1280)
    ap.add_argument('--jobs',type=int,default=3)
    ap.add_argument('--crf',type=int,default=16)
    ap.add_argument('--frames',type=float,nargs='+')
    ap.add_argument('--proof',action='store_true')
    ap.add_argument('--clean',action='store_true',help='Hide narrative captions')
    ap.add_argument('--shots',type=int,nargs='+',help='1-based shot numbers')
    ap.add_argument('--out',type=Path)
    ap.add_argument('--join-only',action='store_true')
    ap.add_argument('--silent',action='store_true')
    args=ap.parse_args()
    if args.width%32 or not 320<=args.width<=3840:ap.error('Width must be a multiple of 32 in 320..3840')
    S=args.width/W
    OUT.mkdir(parents=True,exist_ok=True)
    if args.proof or args.frames:
        timeline=args.frames or [(a+b)/2 for a,b in zip(CUTS,CUTS[1:])]
        for n,t in enumerate(timeline):
            i=max(0,min(round(t*FPS),FPS*72-1))
            name=f'p{n+1:02}' if args.proof else f'f{i:04}'
            paint(i,not args.clean).save(OUT/(name+'.jpg'),quality=95,subsampling=0)
        return
    selection=args.shots or list(range(1,len(LABELS)+1))
    if not all(1<=i<=len(LABELS) for i in selection):ap.error('valid shots 1..24')
    directory=ROOT/'renders'/f'{args.width}-crf{args.crf}-{"clean" if args.clean else "cc"}'
    directory.mkdir(exist_ok=True,parents=True)
    if not args.join_only:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            pending=[pool.submit(render_one,(i-1,args.width,not args.clean,2,
                                            directory/f'{i:02}.mp4',args.crf)) for i in set(selection)]
            for job in as_completed(pending):print(job.result(),flush=True)
    if args.out:join(directory,args.out,not args.silent)


if __name__=='__main__':main()
