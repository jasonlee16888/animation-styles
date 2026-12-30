"""H01 · 过云桥 / Across the Clouds. Three cuts, one articulated crane, no image assets.
From the repository root:
python3 skills/animation-styles/scripts/render.py H01 --scene examples/paper_flight.py --seconds 9 --width 1280 --fps 24 --cadence 24 --out flight.mp4
"""
from functools import lru_cache
from math import atan2, cos, exp, hypot, pi, sin, sqrt, tau
from random import Random
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
import numpy as np

LOGICAL = 960, 540
S = 1.5
PARCHMENT = '#efe0c5'
CREAM = '#f9efd9'
WHITE = '#fff7e7'
TAN = '#d3bc93'
GOLD = '#b68d55'
BRONZE = '#806338'
INK = '#222122'
PINE = '#233c37'
JADE = '#41594b'
SAGE = '#768267'
MOSS = '#9b9f7e'
PUMICE = '#cbc5a4'
RED = '#b83b26'
PAD = 230
W, H = LOGICAL[0]+PAD*2, LOGICAL[1]+110


def bezier(points):
    out = [points[0]]
    for row in points[1:]:
        if len(row)==2:
            out.append(row)
            continue
        x,y=out[-1]
        a,b,c,d,e,f=row
        for i in range(1,16):
            t=i/15
            u=1-t
            out.append((u**3*x+3*u*u*t*a+3*u*t*t*c+t**3*e,
                        u**3*y+3*u*u*t*b+3*u*t*t*d+t**3*f))
    return out


def lerp(a,b,t):
    return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t


def scaled(x):
    return round(x*S)


class Sheet:
    def __init__(self,w=W,h=H,ox=PAD,oy=55,parent=None):
        self.im = Image.new('RGBA',(scaled(w),scaled(h)))
        self.g = ImageDraw.Draw(self.im)
        self.ox,self.oy=ox,oy
        self.origin=0,0
        self.angle=0
        self.k=1.
        self.parent=parent

    def project(self,x,y):
        u,v=self.origin
        c,s=cos(self.angle),sin(self.angle)
        return scaled(self.ox+u+self.k*(x*c-y*s)),scaled(self.oy+v+self.k*(x*s+y*c))

    def p(self,points,fill):
        self.g.polygon([self.project(x,y) for x,y in points],fill)

    def c(self,points,fill):
        self.p(bezier(points),fill)

    def line(self,points,fill,w=1):
        self.g.line([self.project(x,y) for x,y in points],fill,max(1,scaled(self.k*w)),joint='curve')

    def disk(self,x,y,r,col,ry=None):
        u,v=self.project(x,y)
        a,b=scaled(self.k*r),scaled(self.k*(ry or r))
        self.g.ellipse((u-a,v-b,u+a,v+b),col)

    def box(self,x,y,w,h,col):
        self.p([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col)


@lru_cache(maxsize=3)
def fibers(width,height,seed):
    """Pulp, small speckles and long torn fibers in material space."""
    rng=np.random.default_rng(seed)
    grain=rng.normal(127,6,(height,width))
    for step,amplitude in [(4,6),(10,4),(22,3),(80,3)]:
        raw=rng.normal(128,amplitude,(height//step+1,width//step+1)).astype('uint8')
        grain+=np.asarray(Image.fromarray(raw).resize((width,height),Image.Resampling.BICUBIC),float)-128
    mat=Image.fromarray(np.clip(grain,0,255).astype('uint8'))
    d=ImageDraw.Draw(mat)
    R=Random(seed+4)
    for _ in range(width*height//24):
        x,y=R.randrange(width),R.randrange(height)
        a=R.uniform(0,pi)
        w=R.triangular(1,12,2)
        j,k=cos(a)*w,sin(a)*w
        d.line([(x,y),(x+j*.5+.5,y+k*.4+.8),(x+j,y+k)],R.choice([103,115,143,148]),1)
    return mat


def relief(source,thickness,tex=0,small=False):
    """Combine a directional paper edge, raised surface and soft contact shadow."""
    w,h=source.size
    alpha=source.getchannel('A')
    dx=max(1,scaled(thickness*.62));dy=max(1,scaled(thickness))
    shade=Image.new('L',(w,h))
    shade.paste(alpha,(dx,dy))
    shade=shade.filter(ImageFilter.GaussianBlur(radius=max(1,thickness*S*.68))).point(lambda x:x*.52)
    stack=Image.new('RGBA',(w,h),(46,27,14,0))
    stack.putalpha(shade)
    rim=max(1,scaled(min(2.1,thickness*.53)))
    edge=Image.new('L',(w,h))
    edge.paste(alpha,(rim,rim))
    highlights=ImageChops.subtract(alpha,edge).point(lambda x:x*.54)
    edge.paste(alpha,(-rim,-rim))
    contour=ImageChops.subtract(alpha,edge).point(lambda x:x*.30)
    top=source.convert('RGB')
    if tex:
        n=fibers(w,h,1 if not small else 7)
        if tex%2:n=ImageOps.mirror(n)
        top=ImageChops.add(top,Image.merge('RGB',(n,n,n)),offset=-127)
    top.paste((255,247,223),mask=highlights)
    top.paste((76,47,21),mask=contour)
    top.putalpha(alpha)
    return Image.alpha_composite(stack,top)


def add_scud(g,x,y,k):
    """A cut cloud with an open curled edge."""
    p=bezier([(-116,8),(-50,7),(-58,-3,-38,-15,-21,-9),(-15,-28,17,-25,22,-11),
              (38,-14,47,-2,45,4),(67,3,69,12,117,12),(66,16,46,10,24,14),
              (-12,18,-20,6,-76,12),(-114,10)])
    q=bezier([(-66,7),(-30,8,-25,2,-18,-4),(-8,-15,7,-11,4,-4),(2,2,-7,-1,-4,-5)])
    g.p([(x+a*k,y+b*k) for a,b in p],CREAM)
    g.line([(x+a*k,y+b*k) for a,b in q],TAN,1*k)


def mountain(g,points,base,lit,slope,seed):
    r=Random(seed)
    def cut(p,q,roughness):
        if hypot(q[0]-p[0],q[1]-p[1])<6:return [p]
        x,y=lerp(p,q,r.uniform(.38,.62))
        m=x+r.gauss(0,roughness*.6),y+r.gauss(0,roughness)
        return cut(p,m,roughness*.62)+cut(m,q,roughness*.62)
    top=[]
    for a,b in zip(points,points[1:]):top+=cut(a,b,min(11,abs(b[1]-a[1])*.12+2))
    top.append(points[-1])
    g.p(top+[(W,650),(-300,650)],base)
    for k in range(2,len(top)-1):
        x,y=top[k]
        if x < -100 or x > 1150:continue
        if top[k-1][1]>y and top[k+1][1]>y:
            h=r.uniform(16,84)
            g.p([(x,y),(x-6,y+9),(x+3,y+6),(x-h*.25,y+h*.44),
                 (x-h*.1,y+h*.41),(x-h*.65,y+h),(x+h*.22,y+h*.28),(x+2,y+6)],slope)
        if top[k-1][1]>y+1:
            g.p([top[k-1],top[k],(x-r.uniform(4,23),y+r.uniform(11,29))],lit)
    g.line(top,lit,1.4)


def pine(g,x,y,k,col,seed=920):
    r=Random(seed)
    stems=[(0,0),(2,-12),(-4,-25),(-2,-33),(5,-44),(3,-50)]
    def pts(p):return [(x+a*k,y+b*k) for a,b in p]
    g.line(pts(stems),col,3*k)
    for a,b,d,t in [(-.5,-16,-1,19),(-2,-27,1,23),(-1,-33,-1,14),(4,-45,1,10),(2,-51,-1,4)]:
        cx=a+t*d
        g.line(pts([(a,b),(a+.6*t*d,b-2),(cx,b-8)]),col,1.8*k)
        for v in range(-3,4):
            q=cx+v*3.45
            w=b-9+v*v*.47
            g.disk(x+q*k,y+w*k,k*r.uniform(4,7),col,k*r.uniform(3,6))
        u=pts([(cx-14,b-5),(cx+15,b-5)])
        g.line(u,col,1.7*k)


def roof(g,x,y,w,h,tile):
    # Corner tips rise into the sky. The eave curves over a deep fascia.
    l,r=x-w*.5,x+w*.5
    edge=bezier([(l,y-6*h),(l+4*h,y+6*h,x-14*h,y,x,y+1*h),(x+14*h,y,r-4*h,y+6*h,r,y-6*h)])
    g.p([(l+8*h,y),(r-8*h,y),(r-13*h,y+7*h),(l+13*h,y+7*h)],BRONZE)
    cap=bezier([(r,y-6*h),(x+w*.32,y-2*h,x+w*.21,y-8*h,x+4*h,y-16*h),(x-4*h,y-16*h),
                (x-w*.21,y-8*h,x-w*.32,y-2*h,l,y-6*h)])
    g.p(edge+cap,tile)
    g.line(edge,PARCHMENT,1.5*h)
    g.line(cap,GOLD,.82*h)
    for i in range(9):
        u=(i-4)*w/11
        g.line([(x+u*.46,y-h*(14-abs(i)*2)),(x+u,y-h*1.1)],SAGE,.68*h)
    for a,b in edge[1:-1:3]:g.disk(a,b+2*h,1.05*h,GOLD)


def pagoda(g,x,y,k,n=4):
    for q in range(n):
        cy=y-25*q*k
        w=(56-6*q)*k
        g.box(x-w*.5,cy-21*k,w,21*k,CREAM)
        g.box(x-w*.5,cy-23*k,w,9*k,TAN)
        g.box(x-w*.46,cy-12*k,w*.92,10*k,BRONZE)
        for j in range(7):
            g.box(x+w*(j-3)/6-.9*k,cy-22*k,1.9*k,22*k,WHITE)
        g.box(x-w*.65,cy-1*k,w*1.3,3*k,GOLD)
        g.line([(x-w*.64,cy-5*k),(x+w*.64,cy-5*k)],TAN,1.4*k)
        roof(g,x,cy-22*k,w+31*k,k,JADE if q<2 else PINE)
    apex=y-(n*25+11)*k
    g.line([(x,apex-17*k),(x,apex+2*k)],BRONZE,1.7*k)
    for j in range(3):g.disk(x,apex-j*4*k,(3-j*.45)*k,GOLD)
    g.disk(x,apex-15*k,1.6*k,BRONZE)


def bridge(g,cx,y,k):
    # Arch stones share radial edges so the opening reads as one arch.
    r=97*k
    for i in range(-1,2):
        x=cx+2.06*r*i
        curve=[(x-r*.87*cos(j*pi/60),y-r*.72*sin(j*pi/60)) for j in range(61)]
        g.p([(x-r*1.04,y-r*1.05),(x-r*1.04,y),*curve,(x+r*1.04,y),(x+r*1.04,y-r*1.05)],PARCHMENT)
        g.line(curve,BRONZE,3*k)
        def edge(j,t):return x-r*t*cos(j*pi/17),y-.83*r*t*sin(j*pi/17)
        for j in range(17):
            g.p([edge(j,.88),edge(j+1,.88),edge(j+1,1),edge(j,1)],TAN if j%3 else PUMICE)
            g.line([edge(j,.88),edge(j,1)],CREAM,k)
        for f in range(5):
            a=x+(f-2)*.4*r
            g.line([(a,y-.98*r),(a+.17*r,y-.98*r)],TAN,k)
    left,right=cx-r*3.1,cx+r*3.1
    for dy,c,w in [(-1.06,TAN,9),(-1.09,CREAM,4),(-1.18,CREAM,3)]:
        g.line([(left,y+r*dy),(right,y+r*dy)],c,w*k)
    for j in range(31):
        a=left+(right-left)*j/30
        g.box(a-2*k,y-1.205*r,4*k,13*k,PARCHMENT)
        g.disk(a,y-1.20*r,2.3*k,WHITE)


def bamboo(g,x,y,k,lean,seed):
    R=Random(seed)
    for b in range(7):
        u,v=x+lean*b*k,y-b*70*k
        g.p([(u-6*k,v),(u+6*k,v),(u+lean*k+5*k,v-67*k),(u+lean*k-5*k,v-67*k)],PINE)
        g.line([(u+3*k,v-2*k),(u+lean*k+3*k,v-67*k)],JADE,1.7*k)
        g.line([(u-7*k,v),(u+7*k,v)],PINE,3*k)
        if b<2:continue
        x1=u+k*R.choice([-1,1])*R.uniform(27,67)
        y1=v-R.uniform(17,43)*k
        g.line([(u,v),lerp((u,v),(x1,y1),.53),(x1,y1)],PINE,1.8*k)
        for q in range(7):
            angle=q*.62+R.uniform(-.38,.38)-.75
            length=R.uniform(28,70)*k
            ex,ey=cos(angle)*length,sin(angle)*length
            g.c([(x1,y1),(x1+ex*.36-ey*.15,y1+ey*.36+ex*.15,x1+ex*.74,y1+ey*.61,x1+ex,y1+ey),
                 (x1+ex*.48+ey*.07,y1+ey*.55-ex*.2,x1+ex*.15,y1+ey*.1,x1,y1)],R.choice([PINE,JADE,PINE]))


@lru_cache(maxsize=1)
def set_design(cut):
    layers=[]
    def place(g,dep,speed):
        layers.append((relief(g.im,dep,len(layers)+1),speed))
    close=cut==1
    g=Sheet()
    g.box(-PAD,-55,W,H,PARCHMENT)
    cx,cy,r=[(654,142,97),(567,205,183),(422,144,103)][cut]
    g.disk(cx,cy,r,RED)
    g.line([(cx+(r+.8)*cos(j*2*pi/120),cy+(r+.8)*sin(j*2*pi/120)) for j in range(121)],CREAM,1.7)
    g.line([(cx+(r-2)*cos(j*2*pi/120),cy+(r-2)*sin(j*2*pi/120)) for j in range(47,77)],'#d65b36',1.1)
    place(g,1,.028)
    g=Sheet()
    for x,y,k in [(-26,132,1.25),(160,92,.95),(359,138,.71),(602,83,.67),(816,110,1.32),(1051,154,1.1)]:
        add_scud(g,x,y+(36 if close else 0),k*(1.6 if close else 1))
    place(g,2.9,.105)
    sky=85 if close else 0
    for level,(heights,colors) in enumerate([
      ([140,132,215,143,205,111,200,151,185,167,104,188,113,160,135],(PUMICE,CREAM,'#b4b597')),
      ([132,180,144,236,161,205,240,191,214,264,201,147,208,186,154],(MOSS,PUMICE,'#888e6d')),
      ([189,230,203,144,230,274,303,246,303,292,259,252,227,230,176],(SAGE,MOSS,'#63775f')),
      ([195,181,294,231,289,330,351,339,318,361,334,288,215,285,260],(JADE,SAGE,'#314c43'))]):
        g=Sheet()
        R=Random(301+level+cut*4)
        ridge=[(-274+i*112+R.uniform(-27,27),y+sky+(cut-1)*9+R.uniform(-20,16)) for i,y in enumerate(heights)]
        mountain(g,ridge,*colors,112*level+cut)
        if not close and level>0:
            for i,(x,y) in enumerate(ridge[1:-1]):
                for j in range(-4,5):
                    k=R.uniform(.04,.19)*level
                    a=x+j*5*level
                    if level>1:pine(g,a,y+12+abs(j)*7,k,colors[0],j+i*2)
        place(g,2.7+level*.48,.16+level*.095)
        if level in (0,2):
            g=Sheet()
            for j in range(6):
                x=-60+210*j
                y=(208 if level==0 else 299)+sky-12*sin(j*1.91)
                add_scud(g,x,y,R.uniform(1,1.9))
            place(g,3,.195+level*.119)
    g=Sheet()
    gy=368+sky
    g.box(-240,gy,W,303,'#939883')
    R=Random(59)
    for i in range(58):
        y=gy+R.uniform(0,225)
        x=R.uniform(-110,1180)
        w=R.uniform(40,241)
        g.c([(x-w*.4,y),(x-w*.35,y-3,x+w*.1,y+5,x+w*.6,y),(x+w*.1,y+8,x-w*.3,y+2,x-w*.4,y)],
            R.choice([PUMICE,CREAM,MOSS,SAGE]))
    for q in range(23):
        x=cx+R.uniform(-29,29)
        y=gy+R.uniform(2,169)
        w=R.uniform(9,39)
        g.line([(x-w,y),(x+w,y)],CREAM,1.3)
    place(g,3.4,.49)
    g=Sheet()
    # A village built of tiled roofs. Keep it on screen right in all three shots.
    tx,ty=[(787,305),(1075,344),(722,286)][cut]
    g.p([(-250,307+sky),(-80,285+sky),(122,320+sky),(167,341+sky),(275,359+sky),(310,389+sky),(-250,395+sky)],JADE)
    for j in range(9):
        pine(g,20+j*23,332+j*4+sky,R.uniform(.35,1),PINE,j)
    g.p([(tx-164,417+sky),(tx-130,ty+60),(tx-52,ty+45),(tx+7,ty-8),
         (tx+80,ty+3),(tx+148,ty-57),(1200,207+sky),(1200,477+sky)],JADE)
    for j in range(14):
        pine(g,tx-86+j*19,ty+27-j*4,R.uniform(.36,1.26),PINE,j)
    for j in range(6):
        x=tx-87+j*31
        y=ty+43-16*sin(j*.73)
        pagoda(g,x,y,.53 if j!=1 else .61,1+(j%2))
    pagoda(g,tx,ty,1.01 if not close else 1.8,4)
    for i in range(11):
        pine(g,tx-108+i*31,ty+69-R.uniform(1,43),R.uniform(.36,.93),JADE,i+123)
    place(g,4.2,.60)
    g=Sheet()
    bridge(g,490 if cut!=2 else 470,422+sky+72*close,1.84 if close else 1.09)
    for side in (-1,1):
        a=473+side*310
        g.p([(a,298+sky),(a+side*52,280+sky),(a+side*290,366+sky),
             (a+side*300,471+sky),(a-side*48,442+sky)],JADE)
        for j in range(9):
            pine(g,a+side*(j-3)*15,370+sky-j*6,1.25+.37*cos(j),JADE,j+91)
    place(g,5.3,.73)
    g=Sheet()
    for flip in (1,-1):
        def corner(x,y):return (x if flip>0 else 960-x,y+sky)
        for i in range(3):
            g.p([corner(-240,269+i*53),corner(33,351+i*34),corner(171,365+i*39),
                 corner(272,433+i*32),corner(410,485+i*52),corner(501,616),corner(-240,689)],
                [SAGE,JADE,PINE][i])
            for j in range(7):
                x,y=corner(j*48,i*42+361+(j**1.5)*5)
                pine(g,x,y,R.uniform(.32,1.23),[SAGE,JADE,PINE][i],j)
    place(g,7.2,.87)
    g=Sheet()
    if not close:
        for j in range(8):
            x=R.uniform(-175,109)
            bamboo(g,x,600,R.uniform(.81,1.68),R.uniform(-18,29),411+j)
        bamboo(g,991,611,1.18,-10,981)
        bamboo(g,1081,636,1.53,-20,982)
    else:
        bamboo(g,-60,540,1.4,12,195)
    place(g,5.5,1.12)
    return layers


def paste_layer(canvas,im,dx,dy):
    u=scaled(PAD+dx)
    v=scaled(55+dy)
    w,h=canvas.size
    part=im.crop((u,v,u+w,v+h))
    canvas.paste(part,(0,0),part)


def feathers(g,phase,near):
    # Orthographic three-quarter projection of shoulder, elbow and wrist.
    # Flexion is strongest on recovery. Coverts conceal the hinge intersections.
    extend=sin(phase)
    fold=max(0.,cos(phase))
    side=1 if near else -1
    h=extend*.82+side*.06
    project=sqrt(1-min(.999,h*h))
    x0,y0=8*side,-6
    a=x0,y0
    b=x0-19+side*18*project,y0-34*h-7+fold*3
    c=b[0]+9+side*19*project-fold*10,b[1]-38*h+3+fold*18
    tip=c[0]-12+side*12*project,c[1]-20*h+4*fold
    shade=WHITE if near else '#dacbad'
    mid=CREAM if near else '#c9ba9d'
    silver='#e6d8bf' if near else '#bdab89'
    dark='#292728' if near else '#474239'
    rim=GOLD if near else BRONZE

    def blade(root,end,w,col,vein=False):
        rx,ry=root
        ex,ey=end
        dx,dy=ex-rx,ey-ry
        scale=max(.01,hypot(dx,dy))
        ux,uy=-dy/scale*w,dx/scale*w
        median=rx+dx*.7+ux*.12,ry+dy*.7+uy*.12
        shape=[(rx+ux*.35,ry+uy*.35),(rx+dx*.28+ux,ry+dy*.28+uy,ex+ux*.5,ey+uy*.5,ex,ey),
               (ex-ux*.37,ey-uy*.37,rx+dx*.3-ux*.78,ry+dy*.3-uy*.78,rx-ux*.48,ry-uy*.48)]
        trace=bezier(shape)
        g.p(trace,col)
        outline=('#756f61' if col in (dark,INK) else '#b9a889')
        g.line(trace[:16],outline,.59)
        if vein:g.line([(rx,ry),median,lerp(root,end,.94)],outline,.43)

    # Nine splayed primaries followed by shorter, overlapping secondary feathers.
    for j in range(9):
        q=j/8
        a1=lerp(c,tip,q)
        root=a1[0]-30*(1-q),a1[1]
        pull=1.0-fold*.27
        ex=tip[0]-79*(1-q*.92)-6*sin(q*pi)+side*project*(28+q*31)-fold*15
        ey=tip[1]-(8+45*sin(q*1.64))*h*pull+7*fold
        blade(root,(ex,ey),10.2-q*3.6,INK if near and j%2==0 else dark,True)
    for j in range(10):
        q=j/10
        pt=lerp(b,c,q)
        blade(pt,(pt[0]-57-7*q,pt[1]+h*16+7*sin(pi*q)+9),10.1,silver if j<7 else dark,True)
    for j in range(7):
        q=j/7
        pt=lerp(a,b,q)
        blade(pt,(pt[0]-52,pt[1]+h*14+9),9.7,silver,True)
    outline=[a,b,c,tip,(tip[0]-22,tip[1]+5*h),(c[0]-40,c[1]+7*h),
             (b[0]-39,b[1]+12*h),(a[0]-22,a[1]+12)]
    g.p(outline,mid)
    for j in range(14):
        q=j/14
        pt=lerp(a,b,q*2) if q<=.5 else lerp(b,c,(q-.5)*2)
        blade(pt,(pt[0]-35-8*q,pt[1]+h*13+7),7.7,mid if j%3 else silver)
    for j in range(15):
        q=j/15
        pt=lerp(a,b,q*2) if q<.5 else lerp(b,c,(q-.5)*2)
        blade(pt,(pt[0]-19,pt[1]+h*8+5),5.8,shade)
    for i in range(7):
        pt=lerp(c,tip,i/7)
        blade(pt,(pt[0]-27,pt[1]+h*6+5),5.4,mid)
    g.line([a,b,c,tip],shade,4)
    g.line([a,b,c,tip],WHITE if near else CREAM,1.6)


def bird(g,x,y,k,theta,phase,band=True):
    g.origin=(x,y);g.k=k;g.angle=theta
    # Extended legs and toes. The nearer ankle carries a brass band.
    for i in (1,0):
        x1,y1=-60-i*3,7+i*3
        x2,y2=-114-i*4,12+i*6
        g.line([(-27,8+i), (x1,y1),(x2,y2)],INK,2.45-i*.3)
        g.disk(x1,y1,1.85,INK)
        for q in range(3):
            g.line([(x2,y2),(x2-11+2*q,y2+q*1.9-1.5)],INK,1.1)
    if band:
        g.line([(-92,10),(-87,10)],GOLD,4.7)
        g.line([(-92,9),(-87,9)],CREAM,.94)
    feathers(g,phase-.045,False)
    g.c([(-52,1),(-73,-8),(-64,-4,-50,-12,-23,-11),(-13,9),(-72,7),(-59,4),(-75,1)],INK)
    g.c([(-53,-2),(-35,-21,2,-20,26,-11),(38,-7,51,-14,69,-16),
         (81,-18,91,-18,102,-22),(107,-10),(88,-6,67,-7,51,-1),
         (27,7,-5,28,-38,10),(-57,11),(-47,6),(-64,5)],'#dbc8a3')
    g.c([(-61,-6),(-32,-18,-12,-17,17,-12),(36,-8,53,-16,71,-17),
         (90,-18,94,-20,105,-23),(107,-11),(72,-9,67,-13,47,-4),
         (14,7,-2,19,-43,4),(-56,3),(-48,0)],WHITE)
    # The black throat widens under the cheek. A small red crown defines the silhouette.
    g.c([(25,-3),(58,-10,76,-14,92,-17),(99,-19,103,-29,115,-20),
         (117,-16),(110,-12,107,-11,95,-11),(69,-9,62,-11,49,-2),
         (41,2,34,4,25,5)],INK)
    g.c([(84,-18),(93,-21,95,-31,108,-27),(116,-25,117,-20,115,-17),
         (110,-19,105,-21,102,-19),(94,-16,89,-18,84,-18)],CREAM)
    g.c([(96,-25),(99,-31,109,-31,113,-26),(109,-27,102,-22,96,-25)],RED)
    g.line(bezier([(96,-26),(101,-31,109,-30,113,-26)]),WHITE,.7)
    g.disk(108,-20,2.28,INK);g.disk(108,-20,1.48,GOLD);g.disk(108.3,-20,.92,INK)
    g.disk(108.7,-20.4,.39,WHITE)
    g.p([(114,-22),(149,-20.7),(114,-17)],INK)
    g.p([(114,-22),(149,-20.7),(114,-20.1)],GOLD)
    g.line([(118,-21.7),(143,-20.9)],CREAM,.4)
    g.line(bezier([(-18,9),(5,10,18,3,24,0)]),TAN,.9)
    feathers(g,phase,True)
    g.k=1;g.angle=0;g.origin=(0,0)


def falling_leaf(g,x,y,angle,w,col):
    g.k=w;g.angle=angle;g.origin=x,y
    g.c([(-11,0),(-3,-5,5,-2,12,1),(4,1,-6,5,-11,0)],col)
    g.line([(-11,0),(8,.5)],TAN,.4)
    g.k=1;g.angle=0;g.origin=(0,0)


def draw(stage,t):
    if stage.style['id']!='H01':raise ValueError('Use H01. This film has a fixed paper set.')
    cut=0 if t<3 else 1 if t<6.25 else 2
    u=(t, t-3, t-6.25)[cut]/(3,3.25,2.75)[cut]
    u=min(1.,max(0.,u))
    travel=(u-.5)*[106,271,94][cut]
    dolly=(.5-u)*[18,6,32][cut]
    canvas=Image.new('RGB',(scaled(960),scaled(540)),PARCHMENT)
    layers=set_design(cut)
    for layer,speed in layers[:-1]:
        paste_layer(canvas,layer,speed*travel,speed*dolly)
    # The tip lags the wrist and a wind gust relaxes into a glide.
    flap_time=round(t*12)/12
    phase=1.17+tau*(.99*flap_time+.046*sin(flap_time*1.63))
    if t>7.25:
        phase=1.17+tau*(.99*7.25+.046*sin(7.25*1.63))
        w=min(1.,(t-7.25)/.95)
        phase+=(8*tau+pi*.178-phase)*w*(2-w)
    flap=sin(phase)
    if cut==0:
        x,y=101+418*u,326-109*u-38*sin(u*pi)
        k=.62+.38*u;angle=-.20+.21*u
    elif cut==1:
        x,y=404+94*u,277-21*u+14*sin(t*1.75)
        k=1.66+.15*sin(u*pi);angle=-.046+.067*cos(t*1.4)
    else:
        x,y=385+347*u,225-109*u-14*sin(u*pi)
        k=1.08-.65*u;angle=-.18+.07*u
    y-=6*k*flap
    if cut!=1:
        g=Sheet(960,540,0,0)
        for j in range(2):
            v=.15-j*.035
            bird(g,78+156*j+52*t,182+34*sin(j*6.77+t)-26*j,v,-.11,phase-j*1.3-.91,False)
        canopy=relief(g.im,1.4)
        canvas.paste(canopy,(0,0),canopy)
    # Local origin stabilizes the texture on the crane instead of the viewport.
    g=Sheet(640,600,320,300)
    bird(g,0,0,k,angle,phase)
    sprite=relief(g.im,3.8+1.9*k+1.6*flap,2,True)
    canvas.paste(sprite,(scaled(x-320),scaled(y-300)),sprite)
    front,speed=layers[-1]
    paste_layer(canvas,front,speed*travel,speed*dolly)
    g=Sheet(960,540,0,0)
    for j in range(21):
        x=(97*j+(122+31*sin(j*9))*t+30*sin(2*t+j))%1220-100
        y=(j*177+42*t+22*sin(t*3+j*.8))%680-70
        falling_leaf(g,x,y,1.5*t+j,.32+.66*(j%3)/2,(SAGE,JADE,TAN)[j%3])
    leaves=relief(g.im,3)
    canvas.paste(leaves,(0,0),leaves)
    # The custom surface has its own fiber texture and edge lighting.
    stage.im=canvas
    stage.mode='ink'
