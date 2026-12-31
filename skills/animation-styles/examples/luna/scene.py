"""One white cat in three hand-directed worlds. No external art assets.

From the repository root, replace H01 with B03 or H08 for the other cuts.
python3 skills/animation-styles/scripts/render.py H01 --scene skills/animation-styles/examples/luna/scene.py --seconds 8 --width 1280 --cadence 24 --fps 24 --out luna.mp4

The three compositions follow skills/animation-styles/examples/luna/film.en.json.
Edit the model, staging and palette in this file to create a new performance.
"""
from functools import lru_cache
from math import pi, cos, sin, tau, sqrt, floor, exp
from random import Random

from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np

LOGICAL=(960,540)

# Shared material roles keep the markings fixed while the medium changes.
NAMES='ink dark base sky mist moon pale fur shade inner teal lens brass gold blue boot red leaf vein coral water foam stone rim'.split()
SWATCH={
    'H01':('201E21 354540 617A65 E7DECA F8EEDC B9472E F7EBD5 FEF5E3 D4C5AA E4A080 '
           '2E5850 7EB3A3 A4632D E9B85E 255269 527D88 B54126 996331 DA9A49 D76C3C 749389 CEDCC5 6A695B FFF8DF'),
    'B03':('271B3B 45315C 8067AA A995CD D9B5D6 E4B6C0 FFE5BD FFF1D8 C1ACC8 EE9C99 '
           '215765 5BCDC2 C87440 FFD075 294576 4876A1 D85030 BE6543 F7A753 F6814B 716DA6 8BDED3 675782 FFFAD0'),
    # A fixed 16-color palette stays stable from frame to frame.
    'H08':('181435 393674 7663AC 36316B A08AD1 F8C771 E6D8FF FBF0DA A08AD1 F58782 '
           '393674 65DBD7 BD633F F8C771 295291 508ADD E94D57 BD633F F8C771 F58782 393674 65DBD7 7663AC FBF0DA')
}


def rgb(h):
    return tuple(bytes.fromhex(h))


def mix(a,b,u):
    return tuple(round(x+(y-x)*u) for x,y in zip(a,b))


def ease(t,a=0.,b=1.):
    u=min(1,max(0,(t-a)/(b-a)))
    return u*u*(3-2*u)


def approach(t,values):
    for (s,a),(end,b) in zip(values,values[1:]):
        if t<=end:
            return a+(b-a)*ease(t,s,end)
    return values[-1][1]


def arc(x,y,rx,ry,a=0,b=tau,n=40):
    return [(x+rx*cos(a+(b-a)*j/n),y+ry*sin(a+(b-a)*j/n)) for j in range(n+1)]


def path(*keys):
    """A two-coordinate key is a vertex. Six coordinates define a cubic."""
    points=[]
    for key in keys:
        if len(key)==2:
            points.append(key)
            continue
        x0,y0=points[-1]
        x1,y1,x2,y2,x3,y3=key
        for i in range(1,13):
            t=i/12
            u=1-t
            points.append((u**3*x0+3*u*u*t*x1+3*u*t*t*x2+t**3*x3,
                           u**3*y0+3*u*u*t*y1+3*u*t*t*y2+t**3*y3))
    return points


def star(x,y,r,tips=5,a=-pi/2):
    return [(x+cos(a+i*pi/tips)*r*(.45 if i%2 else 1),
             y+sin(a+i*pi/tips)*r*(.45 if i%2 else 1)) for i in range(tips*2)]


class Pen:
    def __init__(self,image,sid,scale,origin=(0.,0.),angle=0.,colors=None):
        self.image=image
        self.canvas=ImageDraw.Draw(image)
        self.sid=sid
        self.zoom=scale
        self.origin=origin
        self.angle=angle
        self.u=scale*cos(angle)
        self.v=scale*sin(angle)
        self.c=colors or dict(zip(NAMES,map(rgb,SWATCH[sid].split())))
        self.paper=sid=='H01'
        self.pixel=sid=='H08'
        self.space=sid=='B03'

    def at(self,x,y,scale=1,angle=0):
        return Pen(self.image,self.sid,self.zoom*scale,self.xy(x,y),self.angle+angle,self.c)

    def xy(self,x,y):
        x0,y0=self.origin
        return x0+x*self.u-y*self.v,y0+x*self.v+y*self.u

    def coords(self,points):
        return [(round(x),round(y)) for x,y in (self.xy(*p) for p in points)]

    def col(self,key):
        return self.c[key] if isinstance(key,str) else key

    def line(self,points,color='ink',weight=2):
        if len(points)>1:
            self.canvas.line(self.coords(points),self.col(color),width=max(1,round(self.zoom*weight)),joint='curve')

    def p(self,points,color,edge=0,depth=0):
        pts=self.coords(points)
        if len(pts)<3:
            return
        fill=self.col(color)
        if self.paper and hasattr(self.image,'heightmap'):
            if depth or self.image.level:
                level=min(252,self.image.level+int(depth*6))
                self.image.heightmap.polygon(pts,level)
        if self.paper and depth:
            # Warm cast shadow and a thin cut bevel on the upper edge.
            d=max(1,round(self.zoom*depth))
            self.canvas.polygon([(x+d//3,y+max(1,d//2)) for x,y in pts],mix(fill,self.c['ink'],.32))
            self.canvas.line(pts+[pts[0]],mix(fill,self.c['rim'],.55),width=max(1,round(self.zoom*1.5)))
        self.canvas.polygon(pts,fill)
        if edge:
            weight=edge*(.48 if self.paper else 1)
            self.canvas.line(pts+[pts[0]],self.c['ink'],max(1,round(self.zoom*weight)),joint='curve')

    def oval(self,x,y,a,b,k,e=0,d=0):
        self.p(arc(x,y,a,b,n=22 if a<10 else 48),k,e,d)

    def glint(self,x,y,r,k='rim'):
        self.p([(x-r,y),(x-r*.15,y-r*.18),(x,y-1.4*r),(x+r*.16,y-r*.16),
                (x+r,y),(x+r*.15,y+r*.16),(x,y+1.4*r),(x-r*.14,y+r*.15)],k)


def ridge(g,rng,y,step,updown,color,deep):
    pts=[]
    for j in range(-2,15):
        x=j*step
        h=y+rng.uniform(-updown,updown)
        pts.extend([(x,h),(x+step*.4,h+rng.uniform(-20,20)),(x+step*.7,h-12)])
    g.p(pts+[(1450,630),(-340,630)],color,0,deep)


def peak(g,x,y,w,h,main,shadow):
    p=g.at(x,y)
    p.p([(-w,h),(-w*.54,.56*h),(-w*.4,.5*h),(-w*.21,.16*h),(0,0),(.09*w,.03*h),
         (.3*w,h*.37),(.48*w,h*.48),(.5*w,.64*h),(1.2*w,h)],main,0,5)
    p.p([(0,0),(.09*w,.04*h),(.3*w,.4*h),(.52*w,.53*h),(.5*w,.66*h),(1.2*w,h),(.34*w,h),
         (.36*w,.74*h),(.14*w,.4*h),(.08*w,.44*h)],shadow)
    for i in range(5):
        p.line([(-12-i*5,43+i*12),(-20-i*6,84+i*18),(-52-i*11,150+i*15)],shadow,1.2)


def cloud(g,x,y,scale,k):
    p=g.at(x,y,scale)
    p.p(path((-112,13),(-98,4,-65,6,-58,-2),(-57,-17,-40,-28,-18,-23),
             (8,-56,53,-49,65,-12),(90,-9,93,5,119,7),(145,8,174,9,175,14)),k,0,4)
    p.line([(-152,22),(30,22)],k,4)


def city(g,rng):
    if g.paper:
        for x,y,w,h in [(-12,6,174,345),(140,108,176,222),(525,99,177,244),(964,43,161,296)]:
            peak(g,x,y,w,h,(182,185,159),(132,148,124))
        cloud(g,505,158,.95,'mist')
        cloud(g,850,170,.65,'mist')
        ridge(g,rng,239,100,51,'base',4)
        # The same little pagoda and moon valley appear from both river banks.
        for x,y,s in [(596,247,.71),(920,220,.98),(136,212,.87)]:
            a=g.at(x,y,s)
            for j,w in enumerate((47,36,25)):
                b=a.at(0,-j*30)
                b.p([(-w,12),(-w,-18),(w,-18),(w,12)],'pale',0,2)
                for i in range(-2,3):
                    b.p([(i*w*.33-3,-12),(i*w*.33+3,-12),(i*w*.33+3,3),(i*w*.33-3,3)],'dark')
                b.p(path((-w-16,-21),(-w*.5,-19,-18,-34,0,-46),(22,-32,w*.6,-18,w+17,-23),
                         (w+8,-14),(-w-7,-14)),'dark',0,5)
                b.line([(-w-4,7),(w+4,7)],'leaf',2)
            a.line([(0,-100),(0,-123)],'dark',3)
            a.oval(0,-120,3,4,'brass')
        ridge(g,rng,282,105,37,'dark',3)
        g.p([(0,247),(1020,242),(1020,333),(0,332)],'base',0,2)
        for x in range(-130,1041,141):
            g.p(arc(x,315,74,66,pi,tau)+[(x+74,355),(x-74,355)],'pale',0,5)
            g.p(arc(x,314,55,51,pi,tau)+[(x+55,352),(x-55,352)],'dark',0,1)
            g.line(arc(x+2,314,58,54,pi,2*pi),'shade',3)
            for j in range(11):
                q=pi+pi*(j+.5)/11
                g.line([(x+60*cos(q),314+56*sin(q)),(x+70*cos(q),314+64*sin(q))],'shade',1.2)
        g.line([(-110,241),(1140,241)],'dark',8)
        g.line([(-110,247),(1140,247)],'pale',5)
        for x in range(-90,1090,33):
            g.line([(x,243),(x,229)],'pale',5)
        g.line([(-110,232),(1140,232)],'pale',3)
    elif g.pixel:
        cloud(g,65,105,.7,'base')
        cloud(g,729,168,1.2,'base')
        cloud(g,961,80,.5,'base')
        ridge(g,rng,251,105,50,'dark',0)
        for x in range(-48,1056,39):
            y=rng.uniform(215,294)+23*sin(x/94)
            for _ in range(2):
                y-=rng.uniform(0,38)
                w=rng.uniform(12,28)
                a=g.at(x,y)
                a.p([(-w,0),(w,0),(w,199),(-w,199)],'base')
                a.p([(3,0),(w,0),(w,188),(3,188)],'dark')
                a.p([(-w-4,0),(0,-w*1.55),(w+5,0)],'ink')
                a.line([(-w-3,-1),(0,-w*1.55)],'mist',4)
                if w>21:
                    a.line([(0,-w*1.5),(0,-w*2.55)],'mist',3)
                    a.p([(2,-w*2.5),(23,-w*2.37),(2,-w*2.1)],'gold')
                for j in range(4):
                    for z in (-10,9):
                        if rng.random()>.4:
                            a.line([(z,12+18*j),(z,19+18*j)],'gold',5)
        ridge(g,rng,308,100,28,'ink',0)
    else:
        cloud(g,170,156,1.3,'mist')
        cloud(g,755,193,1.6,'mist')
        for x,y,s in [(25,148,1.4),(154,231,.66),(536,162,.8),(842,105,1.45),(1010,224,.95)]:
            a=g.at(x,y,s)
            a.p([(-24,200),(-11,0),(17,0),(29,200)],'base',2)
            a.p([(7,0),(14,1),(29,200),(7,200)],'dark')
            for j in range(7):
                a.line([(-12,20+12*j),(-3,19+12*j)],'gold',3)
            a.oval(0,4,74,16,'dark',2)
            a.oval(0,-3,76,16,'mist',1.8)
            a.oval(0,-6,57,11,'base',1.6)
            a.oval(0,-14,32,29,'mist',1.6)
            a.line([(0,-38),(1,-67)],'ink',1.5)
            a.oval(1,-68,3,3,'gold')
            a.line(arc(0,-16,24,19,pi,1.93*pi),'pale',3)
            for j in range(11):
                m=pi*j/10
                a.oval(69*cos(m),2+13*sin(m),2.1,1.6,'gold')
            a.line([(-61,6),(-48,8)],'lens',3)
        ridge(g,rng,286,100,36,'dark',0)
        for i in range(39):
            a=g.at(rng.uniform(-90,1050),rng.uniform(261,319),rng.uniform(.48,1.27))
            a.p([(-27,0),(-19,-19),(13,-19),(24,-2),(22,125),(-25,125)],'base',1.68)
            a.p([(8,-16),(15,-15),(23,3),(22,124),(8,124)],'dark')
            a.oval(0,-2,27,8,'sky',1.5)
            a.line([(-24,-3),(-10,-11),(7,-11)],'mist',1.8)
            if i%3:
                a.p([(-5,-10),(-1,-31),(4,-22),(6,-10)],'dark',1)
                a.line([(-1,-24),(0,-40)],'dark',1.2)
                a.oval(0,-40,1.8,1.8,'gold')
            for j in range(3):
                for z in range(4):
                    a.line([(-19+z*10,10+j*10),(-14+z*10,10+j*10)],'gold' if (i+j+z)%4 else 'lens',2.2)
            a.line([(-20,6),(-21,72)],'mist',1.3)
        for x in range(-125,1080,137):
            g.p([(x-6,289),(x+7,289),(x+11,321),(x-16,321)],'dark',2)
        g.p([(-10,266),(395,303),(971,287),(975,297),(390,311),(-12,277)],'dark',1)
        g.line([(-10,269),(392,303),(972,291)],'gold',2)
        g.line([(-6,264),(380,299),(970,285)],'mist',2)


@lru_cache(maxsize=3)
def backdrop(sid,width,height):
    im=Image.new('RGB',(width,height))
    g=Pen(im,sid,width/960)
    rng=Random(31)
    for y in range(height):
        u=y/height
        col='sky'
        if not g.pixel:
            col=mix(g.c['sky'] if g.paper else g.c['dark'],g.c['mist'],min(1,u*1.95))
        g.canvas.line([(0,y),(width,y)],g.col(col))
    if not g.paper:
        for i in range(220):
            x,y=rng.uniform(0,960),rng.uniform(0,249)
            if i%10==0:
                g.glint(x,y,rng.uniform(3,7),'pale')
            else:
                g.oval(x,y,rng.uniform(.6,1.4),1.2,'pale')
    x,y,r=(713,77,206) if g.space else (698,118,76)
    if g.space:
        g.oval(x,y,r+3,r+3,'pale')
    g.oval(x,y,r,r,'moon',0,6)
    if g.space:
        a=g.at(x,y,1,-.33)
        for n in range(44):
            v=rng.uniform(-r+20,r-20)
            w=sqrt((r-4)**2-(abs(v)+3)**2)
            a.line([(rng.uniform(-w,.2*w),v),(w,v)],rng.choice(['sky','mist','pale']),rng.uniform(1.,5.))
        for t,w in [(86,1),(99,4),(116,1)]:
            a.line(arc(0,8,r*1.76,t,0,pi,n=70),'pale',w)
    if g.pixel:
        for _ in range(42):
            a,b=rng.uniform(-72,72),rng.uniform(-72,72)
            if a*a+b*b<58**2:
                g.oval(x+a,y+b,7,4,'pale')
        g.line(arc(x,y,r,r,.88*pi,1.84*pi),'rim',6)
    if g.paper:
        im.level=10
        heights=Image.new('L',im.size)
        im.heightmap=ImageDraw.Draw(heights)
    city(g,rng)
    if g.paper:
        relief(im,heights,width/960,True)
    g.p([(-1,314),(961,314),(961,543),(-1,543)],'water')
    edge=round(315*width/960)
    # Break the procedural skyline into narrow reflected bands at the waterline.
    for y0 in range(edge,height,max(1,round(width/555))):
        dh=max(1,round(width/555))
        shift=round(rng.uniform(-16,16)*(1+(y0-edge)/height))
        sample=round(edge-(y0-edge)*1.35)-6
        if not 0<sample<edge:continue
        strip=im.crop((0,sample,width,sample+dh))
        wet=im.crop((0,y0,width,y0+dh))
        if not g.pixel:
            strip=Image.blend(wet,strip,.28*(height-y0)/(height-edge)+.14)
        elif rng.random()<.56:
            continue
        im.paste(strip,(shift,y0))
    for j in range(390):
        y=rng.uniform(315,551)
        x=rng.uniform(-50,1020)
        weight=rng.uniform(.6,2.3)*(1+(y-315)/100)
        length=rng.uniform(8,63)
        k=rng.choice(['base','dark','foam','stone'])
        if abs(706-x)<rng.uniform(5,92):
            k=rng.choice(['pale','mist','gold' if not g.paper else 'foam'])
        if not g.pixel:
            k=mix(g.c['water'],g.c[k],rng.uniform(.15,.63))
        g.line([(x-length*.55,y),(x+length*.22,y-1.2),(x+length*.45,y+1),(x+length*.58,y)],k,weight)
    if g.pixel:
        for x in range(0,960,6):
            for j in range(5):
                y=315+j*6+(x//6%2)*3
                g.p([(x,y),(x+3,y),(x+3,y+3),(x,y+3)],'base')
    return im


def branch(g,x,y,a,scale,k):
    b=g.at(x,y,scale,a)
    b.p([(-5,-5),(5,0),(6,-71),(4,-122),(7,-172),(5,-246),(1,-283),(-3,-179),(-7,-129)],k,0,4)
    for i in range(4):
        c=b.at(0,-81-i*59,1,(1 if i%2 else -1)*.85)
        c.line([(-8,3),(0,0),(64,-69)],k,3)
        for j in range(4):
            d=c.at(7+13*j,-7-14*j,1,-.4 if j%2 else .62)
            d.p(path((0,0),(11,-12,41,-16,73,-3),(46,-6,24,7,0,0)),k,0,2)


def water(g,t,focus=1):
    for i in range(24):
        x=(i*337+19*t)%1084-70
        y=319+(i*181)%238
        w=21+8*sin(i+3*t)
        g.line([(x-w*.6,y+1),(x,y),(x+w,y)],'foam',1.65)
    for i in range(16):
        x=13+(i*367)%943
        y=327+(i*213)%193
        rr=((t*1.3+i*.71)%1)
        if rr<.78:
            a=35*rr+1
            g.line(arc(x,y,a*1.7,a*.28,2*rr,4.8-rr,n=17),'foam',1.8)
    if focus!=2:
        for j in range(4):
            g.glint(684+cos(j*9)*71,344+j*34,1.1+2.4*(1+sin(7*t+j*4)),'rim')


def rain(g,t):
    rng=Random(97)
    for i in range(111 if g.paper else 83):
        x,y=rng.uniform(-35,1020),rng.uniform(0,622)
        v=rng.uniform(209,425)
        yy=(y+t*v)%621-55
        xx=(x+t*v*.17)%1070-51
        if 100<xx<550 and yy<370 and i%4:
            continue
        g.line([(xx,yy),(xx+2.2,yy+v*.03)],'foam' if g.paper else 'mist',rng.uniform(.6,1.4))


def stone(g,x,y,w,h):
    a=g.at(x,y)
    a.p([(0,.33*h),(.12*w,0),(.74*w,-4),(.96*w,.18*h),(w,h*.77),(.87*w,h),
         (.07*w,.96*h),(-6,h*.76)],'dark',2,4)
    a.p([(0,.32*h),(.12*w,0),(.74*w,-4),(.96*w,.18*h),(.85*w,h*.34),(.24*w,h*.43)],'stone',1)
    a.line([(.12*w,1),(.24*w,h*.43),(.84*w,h*.34)],'mist',1.6)
    for i in range(1,4):
        a.line([(w*(.17+i*.17),h*.62),(w*(.21+i*.17),h*.81)],'stone',1.8)
    a.line([(w*.12,h*.96),(w*.52,h*.98)],'foam',2.4)
    if g.space:
        a.line([(w*.4,h*.63),(w*.6,h*.61)],'gold',4)


def shore(g,t):
    stone(g,-110,357,295,124)
    stone(g,75,325,189,118)
    stone(g,172,361,259,83)
    stone(g,423,409,71,36)
    g.p([(-26,392),(31,336),(134,317),(200,344),(223,352),(254,358),(209,393),
         (128,397),(91,410),(4,407)],'base',0,4)
    for i in range(17):
        a=g.at(4+i*13,348+12*cos(i*.4),.9,.04*sin(t*3+i)+.57*cos(i*2))
        a.p(path((0,10),(-22,-8,-13,-41,1,-52),(14,-24,18,-3,0,10)),'dark' if i%2 else 'base',1,2)
        a.line([(0,10),(0,-39)],'foam',1.2)


def bloom(g,x,y,s,roll=0):
    p=g.at(x,y,s,roll)
    p.line([(0,0),(1,48)],'dark',3)
    for i in range(5):
        a=p.at(0,0,1,tau*i/5)
        a.p(path((0,0),(-16,-12,-13,-23,-5,-27),(0,-24),(6,-27),(18,-16,8,-5,0,0)),'pale',1,3)
    p.oval(0,0,7,7,'gold',1,2)
    for i in range(4):
        p.oval(4*cos(i*1.58),4*sin(i*1.58),1.4,1.4,'red')


def ear(p,x,y,angle,marked):
    g=p.at(x,y,1,angle)
    g.p(path((-41,0),(-29,-36,-7,-87,1,-85),(17,-84,34,-24,38,2),
             (26,19,-29,18,-41,0)),'fur',3,5)
    g.p(path((-29,0),(-21,-29,-5,-60,1,-61),(11,-56,23,-16,26,5)), 'inner',1)
    g.p([(-14,-5),(-5,-37),(-2,-22),(3,-45),(10,-7)],'coral')
    if marked:
        g.p(path((-24,-43),(-17,-60,-5,-85,1,-85),(14,-84,19,-62,26,-43),
                 (13,-46),(10,-33),(-1,-43),(-14,-36),(-14,-46)), 'ink',1,2)
        g.line([(0,-79),(6,-73),(10,-65)],'stone',2.1)


def eye(g,x,y,k,blink,look):
    a=g.at(x,y,k)
    if blink>.85:
        a.line(path((-18,2),(-10,11,10,11,18,0)),'ink',4.4)
        return
    h=1-blink
    a.oval(0,0,17,22*h,'ink')
    a.oval(1,1,14,19*h,'pale')
    a.oval(1+look,2.7,12.3,17.5*h,'teal',1.5)
    a.oval(1+look,9*h,9.5,8.3*h,'lens')
    a.oval(2+look,1.5+look*.4,8.8,14*h,'ink')
    a.oval(-3+look,-7*h,5.5,6*h,'rim')
    a.oval(7+look,3*h,2.2,2.5*h,'rim')
    a.line(path((-17,0),(-19,-30*h,14,-32*h,17,-2*h)),'ink',3.7)


def lens(g,x,y,s,angle,t):
    p=g.at(x,y,s,angle)
    p.oval(0,0,36,32,'ink',2,4)
    p.oval(0,-2,34,29,'brass',2)
    p.oval(0,-4,31,25,'gold',2)
    p.oval(0,-4,26,20,'teal',2)
    p.p(path((-24,-9),(-18,-28,15,-28,22,-10),(10,-13,-8,-6,-24,2)),'lens')
    p.line(arc(0,-3,29,23,pi*.99,pi*1.61),'pale',2.7)
    p.line([(-15,-4),(-4,-20)],'foam',4)
    p.line([(-8,-3),(3,-19)],'foam',1.7)
    p.line(arc(1,-2,23,17,.19,.86),'lens',1.7)
    p.glint(15,-21,max(.1,5+3*sin(t*5+x)),'rim')
    p.oval(-24,17,2.4,2.3,'ink')


def speak(g,value,shape,scale=1):
    """A held consonant, smile, open vowel, pursed O or small rounded opening."""
    if value<.05 or shape=='closed':return
    half,drop={
        'teeth':(15,6),'wide':(18,13),'open':(15.5,26),
        'round':(10.2,23),'small':(8.6,13)
    }.get(shape,(14,19))
    half*=scale
    drop*=scale
    a=g.at(0,0)
    w=half*(.78+.22*value)
    h=drop*(.32+.68*value)
    if shape in ('round','small'):
        a.oval(0,h*.45,w*.88,h*.54,'ink',1.3)
        if value>.22:a.oval(.2,h*.68,w*.47,max(.8,h*.155),'coral')
    else:
        a.p(path((-w,0),(-w*.36,-2,w*.48,-1,w,0),
                 (w*.75,h*1.11,-w*.64,h*1.35,-w,0)),'ink',1.8)
        if shape=='teeth':
            a.p(path((-w*.77,.35),(-w*.35,-.8,w*.38,-.5,w*.77,.3),
                     (w*.44,h*.72,-w*.48,h*.75,-w*.77,.35)),'pale')
        if h>7:
            a.p(path((-w*.54,h*.52),(-w*.2,h*.29,w*.46,h*.35,w*.54,h*.55),
                     (w*.33,h,-w*.29,h*.97,-w*.54,h*.52)),'coral')
        if h>11 and shape=='open':
            a.p([(-w*.78,.3),(-w*.48,.3),(-w*.61,4)],'pale')


def face(g,t,turn,talk=0,shape='open'):
    # The left ear of the performer stays on screen right throughout the cut.
    flick=sin(16*t)*exp(-4*max(t-1.84,0))*ease(t,1.76,1.94)
    ear(g,-69,-48,-.47+.06*sin(6*t),False)
    ear(g,65,-53,.46+.15*flick,True)
    head=path((-104,-5),(-99,-63,-55,-84,10,-81),(61,-79,96,-55,99,-14),(100,8),
            (113,19),(104,19),(116,35),(105,35),(108,46),(92,45),
            (75,89,-68,96,-95,48),(-111,50),(-105,40),(-120,38),(-109,25),(-118,19),(-105,16))
    g.p(head,'shade',3.2,7)
    g.p(path((-102,-4),(-94,-66,-47,-78,11,-79),(69,-73,95,-44,96,-10),
             (93,13),(103,24),(93,26),(97,39),(82,42),(46,82,-59,68,-78,41),
             (-100,38),(-94,31),(-109,27),(-100,20),(-110,18)),'fur')
    g.p([(-95,-35),(-40,-59),(12,-60),(76,-52),(91,-28),(50,-36),(24,-23),(-17,-37),(-61,-14)],'shade')
    g.p(path((-56,4),(-54,-26,-17,-35,16,-31),(14,-15),(3,-20),(6,-11),
             (-20,-18,-31,-12,-56,4)),'fur')
    b=g.at(turn*13,1)
    for x in [-48,67]:
        b.oval(x,38,16,7,'inner')
        for j in range(3):
            b.line([(x-10+j*7,39),(x-6+j*7,33)],'coral',1.2)
    blink=max(0,1-abs(t-1.25)*8.6)
    look=1.5+1.5*ease(t,.68,1.45)
    eye(b,-25,11,1.14,blink,look)
    eye(b,53,8,.96,blink,look*.79)
    b.line(path((-41,-23),(-31,-29,-16,-29,-9,-23)),'dark',2.6)
    b.line(path((39,-22),(45,-28,56,-29,62,-26)),'dark',2.4)
    b.oval(17,41,19,11,'pale')
    b.p(path((8,30),(8,24,26,24,26,30),(22,36,18,39,15,37)), 'red',1.6)
    b.oval(14,29,2,1.1,'pale')
    speak(b.at(17,41,1,-.032),talk,shape)
    b.line(path((17,36),(14,46,7,45,4,40)),'ink',2.4)
    b.line(path((17,36),(22,45,28,43,29,39)),'ink',2.2)
    for i in range(3):
        g.line([(-72,29+i*9),(-143-i*3,19+i*20)],'ink',2.1-i*.24)
        g.line([(83,25+i*9),(135-i*3,9+i*20)],'ink',2-i*.23)
    g.p([(-104,-40),(-100,-63),(94,-70),(100,-44),(83,-37),(-61,-31)],'leaf',2.7,4)
    g.line([(-102,-42),(-78,-49),(-53,-57)],'gold',2.2)
    g.line([(1,-58),(18,-61),(29,-60)],'ink',14)
    g.line([(1,-60),(18,-63),(29,-62)],'gold',8)
    lens(g,-26,-56,1.12,-.11,t)
    lens(g,52,-61,.99,.06,t)
    g.p([(-102,-50),(-90,-55),(-82,-33),(-96,-29)],'gold',2,2)
    g.oval(-92,-42,3,3,'brass')


def boot(g,x,y,r):
    p=g.at(x,y,1,r)
    p.p(path((-23,-53),(18,-54),(16,-23),(36,-24,47,-14,46,-4),
             (44,4),(31,7),(-24,6),(-27,-9),(-21,-24)),'blue',2.8,4)
    p.p(path((-14,-45),(15,-44),(11,-20),(25,-20,40,-15,42,-6),
             (24,-4),(-9,-6)),'boot')
    p.p([(-26,-57),(23,-57),(22,-42),(-26,-43)],'boot',2.7,3)
    p.line([(-23,-51),(20,-51)],'foam',1.55)
    p.oval(3,-28,7.6,7,'gold',1.8,1.6)
    p.oval(3,-29,3.2,3.3,'brass')
    p.p([(-24,-4),(44,-5),(47,2),(35,8),(-25,7)],'ink')
    p.line([(-8,-2),(38,-2)],'gold',2.1)
    p.line(path((20,-16),(29,-17,34,-15,36,-12)),'rim',2.2)


def limb(g,a,b,c,w,k):
    for col,weight in [('ink',w+5),('shade',w), (k,w*.77)]:
        d=0 if col!=k else -w*.08
        pts=[(x,y+d) for x,y in (a,b,c)]
        g.line(pts,col,weight)
        for x,y in pts:
            g.oval(x,y,weight*.49,weight*.49,col)


def paw(g,x,y,roll,curl):
    b=g.at(x,y,1,roll)
    b.oval(0,0,24,19,'fur',2.4,3)
    for i in (2,1,0):
        v=15-i*3
        b.oval(v-i*4,9+i*4-5*curl,9,9,'fur',1.5)
        b.line([(v-i*4-3,11+i*4-5*curl),(v-i*4,12+i*4-5*curl)],'shade',2)


def luna(g,t,talk=0,shape='open',wave=None):
    if wave is not None:t=1.68
    tick=floor(t*(8 if g.pixel or g.paper else 12))/(8 if g.pixel or g.paper else 12)
    reach=ease(tick,1.82,2.9)
    up=ease(tick,3.08,4.24)
    step=ease(tick,.17,1.54)
    # Feet move only while in the air. The hip follows the two stance changes.
    x=212+121*step+13*reach
    y=298+3*cos(tick*8)-5*sin(step*tau)**2+11*reach+9*exp(-33*(t-1.5)**2)
    p=g.at(x,y)
    tail=[]
    for j in range(36):
        u=j/35
        tail.append((-41-154*u+31*sin(2.36*pi*u),16-76*u*u+18*sin(6*u-3*t)*u))
    for k,w in [('ink',35),('shade',30),('fur',24)]:
        p.line(tail,k,w)
        p.oval(*tail[-1],w*.5,w*.5,k)
    for first,(initial,end,start,stop) in enumerate(((240,369,.14,.78),(180,299,.72,1.47))):
        f=ease(t,start,stop)
        fx=initial+(end-initial)*f
        fy=388-sin(pi*f)*31
        lx=x+(34 if first==0 else -31)
        limb(g,(lx,y+11),((fx+lx)*.5+9,y+36),(fx,fy-26),34,'fur')
        boot(g,fx,fy,-.26*sin(tau*f))
    # The far paw balances the reaching arm.
    if wave is None:
        limb(p,(39,-37),(69,3),(75,24),31,'fur')
        paw(p,75,23,.6,1)
    p.p(path((-41,-61),(21,-75,54,-50,60,-21),(67,25,54,48,22,51),
             (-14,59,-64,50,-62,17),(-59,-30,-48,-44,-41,-61)),'shade',3,5)
    p.oval(-1,2,51,46,'fur')
    p.oval(14,1,33,42,'pale')
    for j in range(2):
        s=p.at(-36,-45,1.08,.1*sin(t*5-j)+.14*j)
        s.p(path((0,-9),(-43,-26,-88,-17-j*9,-125,6-j*27),(-108,13-j*22),(-126,27-j*25),
                 (-80,36-j*28,-44,-2,3,11)), 'coral' if j else 'red',2.1,4)
        s.line([(-79,2-j*15),(-65,-1-j*11),(-52,-3-j*7)],'gold',2.7)
    p.p(path((-64,-48),(-2,-54,37,-51,65,-55),(82,-31,12,-20,3,-17),(-51,-21,-81,-29,-64,-48)),'red',3,3)
    p.line([(-41,-29),(2,-22),(39,-30)],'gold',2.4)
    p.oval(23,-20,13,14,'brass',2,3)
    p.oval(23,-23,10,9,'gold',1)
    p.p(star(23,-23,6),'leaf')
    roll=-.05+.12*ease(tick,.28,1.63)+.14*reach-.06*up+.035*sin(7*tick)
    head=g.at(x+11+24*reach,y-119+10*reach-talk*2,1.04,roll+.016*talk)
    if wave is not None:
        head=g.at(x+11,y-119+6*sin(wave*4.5)-talk*2,1.07,.1+.09*sin(wave*5.3))
    face(head,tick,.72+reach*.12,talk,shape)
    if wave is not None:
        a=.56*sin(wave*8.3)
        elbow=(x+85,y-3)
        palm=(elbow[0]+31*cos(a)+24*sin(a),elbow[1]-48*cos(a)+5*sin(a))
        limb(g,(x-32,y-25),(x-68,y+7),(x-39,y+30),30,'fur')
        paw(g,x-39,y+30,.8,1)
        limb(g,(x+36,y-25),elbow,palm,30,'fur')
        paw(g,*palm,-1.24+a,0)
        return
    px,py=grip(t)
    start=(x-40,y-31)
    elbow=(x-28+81*reach,y+17+21*reach-49*up)
    limb(g,start,elbow,(px,py),32,'fur')
    paw(g,px,py,.33-.7*up+.18*sin(t*3),ease(t,2.75,3.05))


def grip(t):
    f=ease(t,1.96,2.98)
    h=ease(t,3.1,4.24)
    x=190+121*ease(t,.17,1.54)
    return x+(460-x)*f+11*h,311+48*f-63*h+3*sin(7*t)*(1-f)


def leaf(g,t):
    up=ease(t,3.1,4.24)
    v=max(0.,t-3.2)
    lag=.27*sin(8*v)*exp(-2.4*v)
    b=g.at(471+11*up,368-63*up,1,.33-.47*up+lag*.5)
    b.line([(-9,1),(24,-2),(140,4)],'ink',6)
    b.line([(-9,0),(24,-3),(140,3)],'vein',3.2)
    b.p(path((14,-1),(37,-48,87,-25,118,-14),(146,0),(125,7),
             (79,32,52,35,14,-1)),'leaf',2.1,4)
    b.p(path((15,-1),(38,-42,84,-26,118,-14),(146,0),(60,-2)),'vein')
    b.line([(14,-2),(52,-5),(133,-1)],'gold',1.6)
    for j in range(4):
        x=36+j*16
        b.line([(x,-3),(x+11,-17)],'brass',1.4)
        b.line([(x,0),(x+19,14)],'vein',1.3)
    b.oval(92,-9,4.5,2.7,'rim')
    for j in range(3):
        z=t-3.25-.28*j
        if 0<z<.7:
            y=382-62*up-79*z+716*z*z
            if y<423:
                g.oval(514+43*j+28*z,y,2.9,4.6,'foam',1)
            else:
                g.line(arc(531+j*45,424,51*z,6*z,.2,5.8),'rim',1.2)


def boat(g,x,y,s,tilt,riders,phase,voiced=False):
    boat_reflection(g,x,y,s,tilt,phase)
    for j in (0,1,2):
        width=s*(94+15*j+8*sin(phase*4+j*.7))
        g.line(arc(x-8*j*s,y+j*6*s,width,6*s,.2,3.1),'foam' if j!=1 else 'dark',2.6)
    b=g.at(x,y,s,tilt)
    b.p([(-107,-58),(-24,-51),(14,-104),(59,-54),(105,-70),(64,-12),(-72,-9)],'brass',2.1,3)
    b.p([(-46,-37),(14,-104),(60,-42),(27,-28)],'pale',2,2)
    b.p([(14,-104),(60,-42),(28,-28)],'gold',1)
    b.p([(-106,-57),(-23,-50),(-71,-19)],'coral',1)
    for rx,ry,k,j in riders:
        if voiced:dot(b,rx,ry+10,.37,j,phase)
        else:lady(b,rx,ry,k,j,phase)
    b.p([(-110,-62),(0,-36),(109,-70),(62,-3),(-69,0)],'inner',2.3,5)
    b.p([(-110,-62),(0,-36),(-67,-3)],'gold',1.3)
    b.p([(0,-36),(109,-70),(62,-3)],'pale',1.2)
    b.p([(-68,0),(-21,-30),(0,-36),(62,-3)],'vein',1.5)
    b.line([(-100,-57),(-5,-33),(94,-62)],'rim',2.3)
    b.p(star(46,-29,15,5,-1.75),'red',1.15,1.5)
    b.line([(-76,2),(69,-2)],'foam',2.2)


def splash(g,x,y,t,scale=1):
    if not 0<t<.69:return
    for i in range(14):
        a=(1 if i%2 else -1)*(50+i*10)
        h=119+(i*27)%118
        v=y-h*t+395*t*t
        if v<y:
            g.oval(x+t*a*scale,v,2+i%2,2+i%4,'rim')
    g.line(arc(x,y,123*t*scale,21*t,.25,5.9),'foam',2.2)


def lady(g,x,y,s,j,t):
    a=g.at(x,y,s,.12*cos(t*9+j))
    for i in range(3):
        z=-8+7*i
        a.line([(z,1),(z-3,6+sin(t*15-i)),(z+1,7)],'ink',1.4)
    a.oval(9,-3,6.5,6.4,'ink')
    a.oval(-2,-5,11.8,9.6,'red',2,2)
    a.p([(-13,-4),(-5,-8),(7,-5),(7,2),(-11,2)],'red')
    for u,v in [(-7,-8),(1,-4),(3,-11)]:
        a.oval(u,v,2.5,2.3,'ink')
    a.line([(-3,-13),(-7,-9),(-8,-3)],'inner',1.5)
    a.oval(11,-5,1.6,1.9,'rim')
    for k in (0,1):
        a.line([(10+k*2,-9),(10+5*k,-13),(11+6*k,-16)],'ink',1.2)
        a.oval(11+6*k,-16,1.3,1.7,'ink')


def dot(g,x,y,scale,j,t,talk=0,shape='closed'):
    """Ladybug speaking toward screen left. Separate shell, hands, jaw and antennae."""
    tt=t-j*.15
    cheer=ease(tt,3.79,4.24)
    lean=-.08+.047*sin(8*tt)+.09*cheer
    bob=1.7*cos(8.4*tt)
    a=g.at(x,y,scale)
    for k in (-1,1):
        x0=k*20
        a.line([(x0*.8,-24),(x0+3,-10),(x0-2,-3)],'ink',5)
        a.oval(x0-6,-3,10,4,'ink')
    b=a.at(0,-35+bob,1,lean)
    # Three markings identify the lead insect even at wide scale.
    b.oval(19,-2,39,34,'red',3,3)
    b.p(path((-1,-27),(19,-45,57,-23,57,0),(48,-22,20,-22,-1,-12)),'coral')
    for px,py,r in [(21,-21,7.2),(44,-3,8),(28,15,6.6)][:3-j]:
        b.oval(px,py,r,r-.2,'ink')
    b.line(path((15,-33),(30,-30,42,-18,47,-13)),'inner',2.4)
    b.oval(-10,3,29,28,'ink')
    b.oval(-13,11,22,15,'gold',1.7)
    b.line([(-30,13),(6,14)],'brass',3)
    # Hand beats react to the call, then settle on the gunwale.
    for side in (-1,1):
        shoulder=(-10+side*15,4)
        raised=(t<1.44 or 4.02<t<5.16)
        vy=(-52+9*sin(tt*18+side)) if raised else -4+5*sin(tt*9+side)
        tip=(-12+side*(49 if raised else 36),vy)
        b.line([shoulder,(-14+side*35,vy*.38+9),tip],'ink',5)
        b.oval(*tip,7.6,8.3,'pale',1.8,1)
        b.oval(tip[0]-3*side,tip[1]+3,4.4,3.9,'fur',.8)
    h=b.at(-12,-23-talk*1.8,1,-.055+.055*sin(7*tt))
    for side in (-1,1):
        end=(side*(25+5*sin(10*tt+side)),-58+3*cos(11*tt+side))
        h.line(path((side*12,-28),(side*16,-48,side*18,-59,*end)),'ink',2.9)
        h.oval(*end,4.5,5,'gold',1.6)
    h.oval(0,0,40,36,'ink',2.2,3)
    h.oval(-3,4,34,28,'pale')
    h.p(path((-15,-20),(-5,-15,1,-14,8,-22),(3,-10,-4,-11,-15,-20)),'ink')
    blink=max(0,1-abs((tt-1.56)%3.31-1.68)*9)
    for side in (-1,1):
        xx=-6+side*14
        h.oval(xx,2,7.3,max(1.2,10.6*(1-blink)),'ink')
        if blink<.5:
            h.oval(xx-2,-1,2.6,3.4,'rim')
            h.oval(xx+3,6,1.2,1.3,'foam')
        h.line([(xx-6,-11-side*3*(1-cheer)),(xx+5,-11+side*3*(1-cheer))],'ink',1.9)
        h.oval(-4+side*25,12,5,2.8,'inner')
    if talk>.05:speak(h.at(-6,12),talk,shape,.67)
    else:h.line(path((-14,15),(-10,17+6*cheer,-4,18+6*cheer,2,14)),'ink',2.3)
    if tt<1.3:
        h.oval(17,12+10*((tt*2.5)%1),3.2,4.4,'foam',1)


def voice_pose(stage,names):
    for key in names:
        if key in stage.speaking:
            return stage.speaking[key],stage.visemes.get(key,'open')
    return 0,'closed'


def draw(stage,t):
    sid=stage.style['id']
    if sid not in SWATCH:
        raise ValueError('The Luna example has three sets: H01, B03 and H08')
    w,h=stage.size
    voiced=getattr(stage,'voiced',False)
    cat=voice_pose(stage,('小满','ルナ','Luna'))
    bug=voice_pose(stage,('点点','テン','Dot'))
    tick=floor(t*(12 if sid=='B03' else 8))/(12 if sid=='B03' else 8)
    if sid=='H08':t=tick
    # Only the procedurally drawn horizon is cached. All actors are rebuilt from their poses.
    stage.im=backdrop(sid,w,h).copy()
    g=Pen(stage.im,sid,w/960)
    if g.paper:
        heights=Image.new('L',(w,h))
        stage.im.heightmap=ImageDraw.Draw(heights)
        stage.im.level=0
    skytraffic(g,t)
    if t<5.5:
        # A cut brings the viewer close enough to read the paw/leaf contact.
        if voiced and t>=2.5:
            # Keep the muzzle and the leaf in frame together, then follow the boat.
            u=ease(t,3.69,5.26)
            cam=g.at(455,247,1.33+.21*u).at(-476-154*u,-266-38*u)
            water(cam,t)
        elif t>=2.5:
            u=ease(t,3.74,5.5)
            # Centre the close-up on the contact, then follow the bow.
            cam=g.at(480,268,2.33-.26*u,.025*sin(t*4) if g.space else 0)
            cam=cam.at(-553-148*u,-359)
            cam.p([(-200,-200),(1300,-200),(1300,700),(-200,700)],'water')
            pool(cam,t)
            water(cam,t,2)
        else:
            cam=g.at(-9*ease(t,0,2.4),0,1.017)
            water(cam,t)
        stage.im.level=38
        shore(cam,t)
        start=max(0,t-3.4)
        bx=596+99*start**2
        by=427+2*sin(4*t)-10*sin(start*9)*exp(-2.3*start)
        stage.im.level=71
        boat(cam,bx,by,.92,.038*cos(t*5)+.16*exp(-1.9*start)*sin(start*9),[],t)
        stage.im.level=119
        leaf(cam,t)
        stage.im.level=172
        luna(cam,t,*cat)
        if t<2.5:
            splash(cam,372,390,t-.53)
            splash(cam,317,391,t-1.2)
            branch(cam,50,570,-.19+.035*sin(t*2),1.34,'dark')
            bloom(cam,99,392,1.06,.19)
            bloom(cam,139,411,.74,-.3)
            branch(cam,957,579,.21+.026*sin(t*2.6),1.22,'dark')
        if voiced:
            stage.im.level=188
            sx=813-39*ease(t,0,2.5) if t<2.5 else 825-28*ease(t,4.57,5.5)
            dy=34*sin(pi*ease(t,4.13,4.64)) if 4.13<t<4.64 else 0
            stone(g,sx-82,363,314,146)
            bloom(g,sx+103,364,1.24,.42)
            dot(g,sx,391-dy,1.43 if t<2.5 else 1.53,0,t,*bug)
            if t>4:
                for j in range(3):
                    a=(t-4.03-.08*j)
                    if 0<a<1:
                        g.glint(sx-79-j*18,282-50*a-j*12,8*sin(a*pi),'gold')
    else:
        tt=t-5.5
        water(g,t)
        x=approach(tt,[(0,-101),(.67,344),(.91,398),(1.58,426),(2.09,541),(2.5,789)])
        y=403+3*sin(7*t)
        riders=[]
        stage.im.level=70
        if voiced:
            stone(g,-80,344,337,126)
            luna(g.at(-171,22,.89),t,*cat,wave=tt)
        for j in range(3):
            a=.58+j*.37
            u=min(1,max(0,(tt-a)/.33))
            dx=-47+j*42
            if u<1:
                if tt<a:continue
                sx=277-38*j
                fx=sx+(x+dx*1.26-sx)*u
                fy=(396-3*j)*(1-u)+(y-55)*u-114*sin(pi*u)
                if voiced:dot(g,fx,fy,.48,j,t)
                else:lady(g,fx,fy,1.37,j,t)
            else:
                v=tt-a-.33
                y+=2.7+6*sin(16*v)*exp(-5*v)
                riders.append((dx,-42-8*abs(dx)/44+1.1*cos(v*7),1.09,j))
        boat(g,x,y,1.27,.044*sin(tt*7),riders,t,voiced)
        stage.im.level=131
        stone(g,-70,399 if voiced else 387,328,102)
        stone(g,178,399,130,56)
        for j in range(3):
            a=.58+j*.37
            if tt<a:
                sx=259-38*j+18*ease(tt,.2,a)
                if voiced:dot(g,sx,396-3*j,.48,j,t)
                else:lady(g,sx,396-3*j,1.37,j,t)
        if not voiced:branch(g,38,558,-.2,1.33,'dark')
        else:branch(g,-26,551,-.19,.73,'dark')
        if not voiced:bloom(g,123,384,1.2,-.13)
        bloom(g,68,358,.84,.2)
        branch(g,946,548,.27,1.1,'dark')
    if g.paper:relief(stage.im,heights,w/960)
    rain(g,t)
    tint(stage,g)



def relief(im,z,s,bg=False):
    """Cast soft shadows only onto lower layers in light from the upper left."""
    for d,strength in ((7,1.6),(3,1.25)):
        dx,dy=max(1,round(s*d*.63)),max(1,round(s*d))
        shifted=Image.new('L',z.size)
        shifted.paste(z,(dx,dy))
        shadow=ImageChops.subtract(shifted,z)
        shadow=shadow.point([min(140,int(v*strength)) for v in range(256)]).filter(ImageFilter.GaussianBlur(dy*.54))
        im.paste((46,27,15),(0,0,*z.size),shadow)
        if d==3:
            rim=ImageChops.subtract(z,shifted)
            im.paste((255,250,220),(0,0,*z.size),rim.point([min(97,v*2) for v in range(256)]))
    if not bg:
        fiber=papergrain(im.size)
        im.paste(ImageChops.add(im,fiber,offset=-128),(0,0))


@lru_cache(maxsize=2)
def papergrain(size):
    """Fine ridges and overlapping threads in the cut stock."""
    w,h=size
    rng=np.random.default_rng(2026)
    y,x=rng.standard_normal((2,h,w),dtype=np.float32)
    fibers=np.roll(x,1,axis=1)+np.roll(x,2,axis=0)+np.roll(x,(-1,1),axis=(0,1))+np.roll(x,(2,-1),axis=(0,1))
    base=(128+y*2.5+x*2.8+fibers*2.4).clip(0,255).astype('uint8')
    im=Image.fromarray(base)
    r=Random(33)
    pen=ImageDraw.Draw(im)
    for _ in range(w*4):
        xx,yy=r.randint(0,w),r.randint(0,h)
        pen.line([(xx,yy),(xx+r.randint(-4,9),yy+r.randint(-8,6))],r.randint(110,143))
    return im.convert('RGB')



def skytraffic(g,t):
    if g.space:
        for z in range(3):
            st=t-z*.48
            x=1050-79*st-48*z
            y=111+15*z+26*sin(x/260)
            a=g.at(x,y,1-.21*z,.21*cos(x/290))
            for i in (0,1):
                a.line([(13,4*i),(77,3*i-1),(132,2*i-5)],'pale' if i else 'mist',1.3)
            a.p([(-25,0),(-18,-4),(-8,-5),(2,-10),(12,-9),(16,-3),(22,0),(18,4),(-17,4)],'dark',1.6)
            a.p([(-25,0),(-8,-5),(14,-4),(5,1)],'pale')
            a.line([(-8,-2),(-1,-2)],'lens',2)
            a.p([(-5,2),(15,4),(23,14),(12,13)],'base',1.2)
            a.glint(22,0,4+2*sin(t*6+i),'gold')
    elif g.pixel:
        for j in range(12):
            x=(j*143)%928+18
            y=16+(j*91)%149
            if int(t*4+j)%6<3:
                g.glint(x,y,3+3*(j%2),'gold')
    else:
        for j in range(4):
            x=(473+41*t+82*j)%1200-45
            y=91+20*sin(t*.88+j*.72)
            a=g.at(x,y,.56-j*.055,.02)
            v=-12*cos(5*t-j*.94)
            a.p(path((-18,v),(-13,v,0,-7,0,2),(4,-4,11,v-5,21,v),(9,v+4,3,5,0,7)),
                'dark',0,2)


def boat_reflection(g,x,y,s,tilt,t):
    # Each band reflects the moving triangular hull around the same waterline.
    for i in range(11):
        dx=sin(t*5+i)*6*s
        w=s*(69+i*2)
        y0=y+s*(4+i*3.3)
        color='gold' if i%3 else 'pale'
        if not g.pixel:
            color=mix(g.c['water'],g.c[color],(.39+.11*cos(i*3.2+t*5))*(1-i/14))
        elif i%3:
            continue
        g.line([(x+dx-w,y0+tilt*w),(x+dx-10,y0),(x-w*.05,y0+2)],color,1.8*s)
        g.line([(x+dx+4,y0),(x+dx+w,y0-tilt*w)],color,2.4*s)
    if not g.pixel:
        g.line([(x-69*s,y+1),(x+63*s,y+2)],'dark',4.4*s)


def pool(g,t):
    r=Random(187)
    for j in range(174):
        x=r.uniform(245,1014)+6*cos(4*t+j)
        y=r.uniform(187,526)
        k='mist' if j%4 else 'dark'
        if g.pixel:
            if j%3:continue
            k='base'
        else:
            k=mix(g.c['water'],g.c[k],.18+.12*cos(t*2+j))
        w=r.uniform(5,44)
        g.line([(x-w*.5,y),(x,y+1),(x+w*.5,y)],k,r.uniform(.7,2.7))
    for j in range(4):
        x=576+j*73+5*t
        y=267+58*cos(j*12+t*.43)
        g.glint(x,y,1.8+1.8*cos(4*t+j),'rim')


def tint(stage,g):
    if g.space:
        # Local orange lamps and reflected aqua light retain the dark plum contour.
        im=stage.im
        mask=im.resize((360,203),Image.Resampling.BILINEAR)
        hi=mask.convert('L').point(lambda k:max(0,min((k-189)*2,86)))
        streak=mask.filter(ImageFilter.GaussianBlur(4.3))
        weight=hi.filter(ImageFilter.GaussianBlur(4.5))
        light=Image.composite(streak,Image.new('RGB',mask.size),weight)
        stage.im=ImageChops.screen(im,light.resize(im.size,Image.Resampling.BILINEAR))
