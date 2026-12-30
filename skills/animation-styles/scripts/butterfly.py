"""H08 · Midnight pollen. 180 x 320 original pixel art, 8 poses per second."""
from math import sin,cos,tau
from PIL import Image, ImageDraw, ImageColor
from random import Random

LOGICAL = (180,320)
PATH = [(18,157),(29,148),(40,152),(47,158),(54,157),(60,142),(68,132),(81,124),(93,114),(104,111),(116,116),(127,117),(134,110),(138,96),(146,84),(157,80)]

def draw(s,t):
    t = t % 2.0
    tick = min(15, int(t*8))
    rng = Random(23)
    ink,dark,base,light,gold = s.ink,s.dark,s.base,s.light,s.accent
    low,tw,vel,haze,cloud,lilac,teal,leaf,lemon,cream,toast = map(ImageColor.getrgb,
          ['#0d0d25','#262452','#504790','#a487bf','#bb9abf','#adace3','#266080','#68afb0','#ffe54e','#fff8c7','#bd592d'])
    # Work directly at native resolution. Stage.finish uses nearest-neighbor for H08.
    s.im=im=Image.new('RGB',LOGICAL,ink)
    d=ImageDraw.Draw(im)
    def dot(x,y,c):
        d.point((x,y),c)
    def band(y,c):
        d.rectangle((0,y,179,319),c)
        for iy in range(y-5,y):
            for ix in range(180):
                if (ix+iy)%2==0 and (iy>=y-3 or ix%4 < 2): dot(ix,iy,c)
    for y,c in [(24,tw),(62,dark),(99,vel),(140,base),(177,haze),(192,cloud)]: band(y,c)
    def star(x,y,r,c):
        if r<1: dot(x,y,c)
        else:
            d.line((x-r,y,x+r,y),c)
            d.line((x,y-r-1,x,y+r+1),c)
            if r>1:
                for h in (-1,1):
                    for j in (-1,1): dot(x+h,y+j,c)
    for i in range(52):
        x=rng.randrange(4,175)
        y=rng.randrange(4,136)
        if (x-45)**2+(y-44)**2<670: continue
        k=(i*3+tick)%10
        star(x,y,int(i%6==0 and k>5),[base,lilac,light,cream][min(k,9-k)//2])
    for i,(x,y) in enumerate([(18,80),(96,28),(77,81),(149,29),(166,142),(26,106)]):
        star(x,y,2 if (tick+2*i)%9<4 else 1,gold if i%2==0 else light)
    # The crescent and its thin violet halo.
    for y in range(12,75):
        for x in range(13,77):
            a=(x-45)**2+(y-44)**2
            b=(x-53)**2+(y-37)**2
            if a<26**2 and (x+y)%2==0 and b>18**2: dot(x,y,dark)
            if a<19**2 and b>17**2: dot(x,y,cream if a<17**2 or b>19**2 else light)
    for i,(x,y,z) in enumerate([(3,68,39),(123,61,44),(163,53,18),(10,123,32),(92,164,75)]):
        x+=(tick//3)*(-1 if i%2 else 1)
        for dx,dy,length,h in [(0,0,z,1),(6,-2,z-11,2),(10,-4,z//3,2),(-8,2,z-2,0)]:
            d.rectangle((x+dx,y+dy,x+dx+length,y+dy+h),base if i<3 else haze)
    # Distant ridges, then the meadow's silhouette.
    for n,(y,c) in enumerate([(187,vel),(203,dark),(212,tw),(244,ink),(281,low)]):
        for x in range(180):
            a=round(y+10*sin(x*.041+2*n)+5*sin(.115*x+n)+rng.random()*2)
            d.line((x,a,x,319),c)
            if n>=2 and rng.random()<.25:
                h=rng.randrange(3,24)
                d.polygon([(x-3,a+3),(x+2,a-h),(x+3,a+3)],c)
    def blade(x,y,side,w,h,fill,accent):
        def pt(xx,yy): return x+round(side*w*xx),y-round(h*yy)
        d.polygon([pt(0,0),pt(.11,.59),pt(.38,.84),pt(.58,.94),pt(1,1),pt(.8,.43),pt(.58,.18),pt(.3,.09)],fill)
        d.line([pt(.05,.08),pt(.36,.52),pt(.76,.85)],accent)
        d.line([pt(.37,.84),pt(.58,.94),pt(1,1)],accent)
    for i in range(19):
        x=rng.randrange(180)
        y=rng.randrange(260,351)
        blade(x,y,(-1)**i,rng.randrange(8,34),rng.randrange(28,65),tw,dark)
    def flower(x,y,phase,size):
        x+=round(2*sin(tau*t*.5+phase))
        bend=1 if phase==0 else -1
        def stem(u):
            return (round(x+19*bend*u+5*sin(4*u+phase)*u),round(y+(329-y)*u))
        points=[stem(i/32) for i in range(33)]
        d.line(points,low,6)
        d.line(points,teal,4)
        d.line([(a-1,b) for a,b in points],leaf,1)
        for i,u in enumerate([.32,.47,.65,.79]):
            a,b=stem(u)
            blade(a,b,bend*(-1)**i,25+i*3,23+i*2,teal if i<2 else dark,leaf if i<2 else teal)
        # Two whorls of petals, each with its own ridge, veins and highlights.
        for row in range(2):
            for i in range(7):
                a=tau*(i+.5*row)/7+phase+t*.04
                w=size*(.84 if row==0 else 1)*(.93+sin(i*2)*.07)
                def p(l,r):
                    return x+round(w*(l*cos(a)-r*sin(a))),y+round(.76*w*(l*sin(a)+r*cos(a)))
                shape=[p(.15,0),p(.4,-.19),p(.69,-.26),p(.93,-.16),p(1,-.02),p(.95,.01),p(.98,.09),p(.85,.22),p(.58,.24),p(.28,.12)]
                d.polygon(shape,base if row==0 else light,outline=dark)
                d.polygon([p(.15,0),p(.34,-.1),p(.69,-.19),p(.95,-.07),p(.62,-.04),p(.37,.12)],lilac if row else haze)
                if row:
                    d.line([p(.7,.17),p(.85,.12),p(.92,.05)],cream)
                    d.line([p(.25,0),p(.58,.02)],base)
        d.ellipse((x-9,y-5,x+9,y+7),dark)
        d.ellipse((x-8,y-5,x+8,y+5),toast)
        d.ellipse((x-7,y-5,x+7,y+3),gold)
        for i in range(12):
            q=i*2.41
            dot(x+round(6*cos(q)),y-1+round(4*sin(q)),cream if i%3 else toast)
        d.line((x-3,y-3,x+2,y-3),cream,2)
    flower(129,158,2,32)
    flower(45,204,0,39)
    for i in range(19):
        x=rng.randrange(-12,192)
        y=rng.randrange(324,366)
        blade(x,y,(-1)**i,rng.randrange(18,46),rng.randrange(29,91),low,tw if i%3 else dark)
    for i in range(24):
        x=rng.randrange(5,174)
        y=rng.randrange(196,314)-round(4*sin(t*2+i))
        k=(i+tick)%11
        if k<7: star(x,y,int(k==3),gold if 1<k<6 else base)
    # A fan of four articulated wings with black seams, veins and yellow eyespots.
    bx,by=PATH[min(15,tick)]
    for n in range(1,min(7,tick+1)):
        x,y=PATH[tick-n]
        star(x-4,y+6+n,1 if n==3 else 0,gold if n<5 else haze)
    angle=.63+.32*sin(tick*1.52)
    def local(x,y):
        return bx+round(x*cos(angle)-y*sin(angle)),by+round(x*sin(angle)+y*cos(angle))
    def draw_wing(side):
        f=[1,.66,.30,.78][tick%4]
        if side>0:f*=.87
        def p(x,y): return local(side*(1+x*f),y-abs(x)*.26*(1-f))
        def shape(points,c,edge=None):
            d.polygon([p(*u) for u in points],c,outline=edge)
        shape([(0,1),(9,-2),(15,4),(15,9),(12,12),(10,12),(9,16),(7,12),(4,12),(2,9)],ink)
        shape([(1,2),(9,0),(13,4),(12,8),(9,10),(6,10),(3,7)],gold)
        shape([(2,2),(10,1),(11,5),(8,7),(5,7)],lemon)
        shape([(0,1),(2,-7),(7,-14),(14,-18),(20,-18),(21,-14),(20,-7),(17,-4),(17,0),(11,3),(5,3)],low)
        shape([(1,0),(4,-8),(9,-13),(15,-16),(18,-15),(17,-9),(14,-3),(8,1)],gold)
        shape([(2,-1),(5,-9),(11,-13),(15,-14),(15,-9),(12,-4),(6,-1)],lemon)
        d.line([p(2,-2),p(10,-7),p(16,-7)],toast)
        d.line([p(3,-4),p(7,-10),p(12,-13)],cream,2)
        for x,y in [(18,-13),(18,-10),(15,-4),(14,-1),(11,8)]:
            dot(*p(x,y),cream)
        d.line([p(0,-6),p(1,-10),p(4,-12)],low)
    for side in (-1,1):draw_wing(side)
    d.line([local(0,-6),local(0,7)],low,3)
    d.line([local(0,-3),local(0,3)],gold)
    a,b=local(0,-6)
    d.ellipse((a-2,b-2,a+2,b+2),low)
    dot(a,b-1,cream)
