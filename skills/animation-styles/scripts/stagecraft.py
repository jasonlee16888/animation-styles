"""Storyboard renderer. Coordinates on keyframes are canvas fractions; angles are degrees."""
import math
import zlib
from math import sin, cos, pi, tau, radians
from PIL import Image, ImageColor

from paint import Stage, mix
from brush import Brush
from cast import ACTORS
from story import FISH, WINGS, WHEELS, HUMAN, LANDMARK, EXTRA, WATER, TOKENS, default_action
from world import environment, atmosphere
from style import one


def paint(p,c):
    return getattr(p,c) if c in TOKENS else ImageColor.getrgb(c)


def interpolate(item,q,k,initial):
    points=[(frame['at'],frame[k]) for frame in item.get('keys',[]) if k in frame]
    v=item.get(k,initial)
    if not points: return v
    if k in item and points[0][0]>0: points.insert(0,(0,v))
    if q<=points[0][0]: return points[0][1]
    for (a,x),(b,y) in zip(points,points[1:]):
        if q<=b:
            t=(q-a)/(b-a)
            if item.get('ease')=='smooth': t=t*t*(3-2*t)
            return x+(y-x)*t
    return points[-1][1]


def layer(p,item,q):
    x,y,s,r=(interpolate(item,q,k,v) for k,v in (('x',.5),('y',.5),('scale',1),('angle',0)))
    g=Brush(p,x*p.width,y*p.height,s,angle=radians(r))
    c=paint(p,item.get('color','accent'))
    w,h=item.get('width',70),item.get('height',70)
    shape=item['type']
    if shape=='star': g.star(c,0,0,w/2)
    if shape=='ellipse': g.dot(c,0,0,w/2,h/2)
    if shape=='rect': g.box(c,-w/2,-h/2,w,h)
    if shape=='line': g.line(c,item['points'],item.get('stroke',4))
    if shape=='poly': g.poly(c,item['points'])


def actor_pose(p,shot,item,index,q,t,camera):
    name=item['kind']
    act=item.get('action',default_action(name))
    w,h=p.width,p.height
    direction=item.get('direction',1)
    speed=item.get('speed',1)
    t=t*speed+index*.23
    if act=='dash': t*=1.34
    many=len(shot.get('actors',[]))>1
    step=1.0 if camera=='locked' else (.36 if camera=='follow' else .64)
    moving=act not in ('idle','wave','dance','cast','bloom','grow','rise','fall','spin','spout') and name not in LANDMARK
    travel=(.41 if many else .63)*step if moving else 0
    if name in WHEELS and act=='idle': travel=0
    x=.5+(q-.5)*travel*direction
    if many:
        if index==0: x-=.116*direction
        else: x+=(.202 if index%2 else -.28)*direction
    if name=='train': x+=.105*direction
    s=min(w/538,1.0)*([1.32,1.44,1.17,1.21,1.38][int(p.style['id'],36)%5])
    if w<340: s*=1.12
    if name in WHEELS: s*=.92
    if name in ('dragon','fireworks'): s*=.9
    if name in ('bee','butterfly','kite','dragonfly','bird','lantern'): s*=.86
    if many: s*=.82 if index==0 else .56
    if index>1: s*=.75
    bob=sin(t*2.7+index*.35)
    r=0
    ground=424
    if shot['world'] in ('street','city','rooftop'): ground=444
    if shot['world'] in WATER: ground=398
    footing=98 if name in HUMAN else 86
    if name in ('horse','deer'): footing=92
    if name in WHEELS: footing=53
    if name in LANDMARK: footing=106
    y=ground-footing*s
    shadow=True
    if name in WINGS|FISH|{'lantern','sun','planet','fireworks'} or act in ('fly','rise','fall','drift'):
        y=244 if not many else (223 if index==0 else 154)
        shadow=False
        y+=bob*15
        r=.058*cos(t*2.7)
        if name in FISH and shot['world'] in WATER:
            y=359+s*18+bob*9
        if name in ('ufo','fireworks','planet','sun'): r=0
        if name in ('butterfly','kite','dragonfly','bee','bird','paperplane'):
            y+=sin(t*1.76)*36
            r+=cos(t*1.76)*.16
        if act in ('rise','fall'):
            k=1 if act=='rise' else -1
            y=260-k*min(241,520-212*s)*(q-.5)+bob*7
            if name in ('rocket','plane','paperplane','bird'): r=-k*1.16+.04*bob
        elif name=='rocket': r=-.18+.08*bob
    if name in ('ship','boat'):
        shadow=False
        y=381+bob*5
    if act=='jump':
        phase=math.sin(pi*q)**2
        y-=phase*(128 if name not in FISH else 188)
        r=-.22*sin(tau*q)
    if name in HUMAN or name not in WHEELS|LANDMARK|WINGS|FISH|{'ship','boat'}:
        if act in ('walk','run','dash','umbrella','dance'):
            y-=abs(sin(t*(5.5 if act in ('walk','umbrella','dance') else 10.8)))*(5 if act=='walk' else 13)*s
        if act in ('idle','cast','wave'): y+=sin(t*3)*2.4
        if act=='dance': r=.132*sin(t*5.5)
    if act=='spin' and name!='planet': r=tau*q
    if act=='grow' and name!='flower':
        value=.18+.82*min(1,2*q)
        y+=(1-value)*s*footing
        s*=value
    x=interpolate(item,q,'x',x)*w
    y=interpolate(item,q,'y',y/h)*h
    s=interpolate(item,q,'scale',s)
    r=radians(interpolate(item,q,'angle',math.degrees(r)))
    if 'y' in item or any('y' in row for row in item.get('keys',[])):
        shadow=False
    if shadow:
        shadow_w=115 if name in WHEELS else 86 if name not in HUMAN else 56
        p.oval(x,ground+4,s*shadow_w*(.66 if act=='jump' else 1),s*8,mix(p.ink,p.dark,.55))
    g=Brush(p,x,y,s*direction,s,r*direction)
    if name=='train':
        p.line([(0,y+53*s),(w,y+53*s)],p.ink,6)
        p.line([(0,y+61*s),(w,y+61*s)],p.light,2)
    if act in ('dash','run','fly','sail') and (p.style['id'][0] in 'CF' or act=='dash'):
        for j in range(14):
            v=(t*1.8+j*.137)%1
            xx=-77-v*233
            yy=cos(j*78)*107
            g.line(p.light if j%3==0 else p.ink,[(xx,yy),(xx+36+v*45,yy-1)],1.4+j%2)
    ACTORS[name](g,t,name,paint(p,item.get('color','accent')),act)


def frame(style,shot,t,width,height):
    w=540*width/height
    p=Stage(style,width,height,(w,540))
    q=min(1,max(0,t/shot['seconds']))
    sid=style['id']
    camera=shot.get('camera','auto')
    actors=shot.get('actors',[])
    if camera=='auto':
        camera={'A':'follow','B':'push','C':'follow','D':'push','E':'pan','F':'locked',
                'G':'follow','H':'pan','I':'locked','J':'pull'}[sid[0]]
    seed=int(shot.get('seed',zlib.crc32(shot['world'].encode())%255))
    speed={'locked':0,'follow':126,'pan':77,'push':19,'pull':-21}[camera]
    if actors:
        lead=actors[0]
        speed*=lead.get('direction',1)*lead.get('speed',1)
        if lead.get('action') in ('idle','cast','wave','bloom','dance','grow','spin') and camera=='follow': speed=0
        if lead.get('action')=='dash': speed*=1.56
    dx=t*speed
    environment(p,shot,t,dx,seed)
    for item in shot.get('layers',[]):
        if item.get('behind'): layer(p,item,q)
    for j in range(len(actors)-1,-1,-1):
        actor_pose(p,shot,actors[j],j,q,t,camera)
    for item in shot.get('layers',[]):
        if not item.get('behind'): layer(p,item,q)
    atmosphere(p,shot,t,dx,seed)
    if camera in ('push','pull'):
        u=q*q*(3-2*q)
        scale=1+(.15 if sid[0]=='C' else .096)*(u if camera=='push' else 1-u)
        x,y=p.size
        bx,by=(1-1/scale)*x*.5,(1-1/scale)*y*.5
        p.im=p.im.crop((bx,by,x-bx,y-by)).resize(p.size,Image.Resampling.NEAREST if p.mode=='pixel' else Image.Resampling.BILINEAR)
    return p.finish()


def frames(data, width, height, fps):
    position=0
    end=0
    for shot in data['shots']:
        style=one(shot.get('style',data.get('style','A01')))
        cadence=style['render']['fps']
        prior=-1
        end+=shot['seconds']*fps
        count=round(end)-position
        if count<1: raise ValueError("A shot is shorter than one output frame")
        for j in range(count):
            tick=j*cadence//fps
            if tick!=prior:
                pixels=frame(style,shot,tick/cadence,width,height).tobytes()
                prior=tick
            yield pixels
        position+=count
