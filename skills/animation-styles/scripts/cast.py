"""Original articulated actors. A local +x axis is forward, y is down."""
from math import pi, tau, cos, sin, sqrt
from random import Random
from brush import mix

ACTORS={}
def actor(*names):
    def bind(func):
        for name in names:
            ACTORS[name]=func
        return func
    return bind


def eyes(g,x,y,t,r=6):
    blink=.13 if (t+.18)%3.12<.13 else 1
    g.dot(g.i,x,y,r,r*1.23*blink)
    if blink>.4: g.dot(g.l,x+r*.26,y-r*.48,r*.32)


def ribbon(g,x,y,t,c,w=15,length=109):
    pts=[]
    for k in range(17):
        q=k/16
        pts.append((x-q*length,y+q*(16*sin(q*5.3-t*5.5)+10*sin(q*9-t*3.1)-7)))
    g.poly(c,[*pts,*[(u,v+w*(1-j*.022)) for j,(u,v) in reversed(list(enumerate(pts))) ]],1)
    g.line(mix(c,g.l,.43),[(u,v+3) for u,v in pts],1.6)


@actor('koi','whale','shark','fish')
def fish(g,t,name,color,action):
    ink,d,b,l,a=g.i,g.d,g.b,g.l,color
    whale=name=='whale'
    shark=name=='shark'
    v=sin(5.7*t)
    c=(d if whale or shark else (l if name=='koi' else a))
    top,bot=[],[]
    for j in range(32):
        u=j/31
        x=-108+u*219
        y=v*23*(1-u)**2+3*cos(u*5)
        radius=(4*(1-u)+sqrt(max(0,1-(2*u-1)**2))*(.19+.98*u)*(74 if whale else 57))
        top.append((x,y-radius))
        bot.append((x,y+radius*.75))
    tail=g.at(-103,v*23,angle=.34*v)
    tail.path(a if not whale else b,[(6,-7),(-16,-42,-53,-37,-64,-40),(-54,-18,-49,-5,-23,0),
              (-52,6,-58,23,-61,38),(-17,38,2,13,6,8)],2)
    tail.path(l,[(-6,0),(-20,5,-37,17,-47,28)],stroke=2)
    g.poly(a if not whale else d,[(-37,-22),(-38,-78 if shark else -49),(13,-39),(22,-26)],2)
    g.poly(c,top+bot[::-1],2.6)
    g.path(mix(c,l,.84),[(-66,8),(-20,15,54,34,103,7),(87,51,0,44,-66,8)])
    if name=='koi':
        for x,y,rx,ry in [(57,-18,22,17),(21,2,20,16),(-14,-14,14,11),(-43,0,10,8),(74,-5,9,9)]:
            g.dot(a,x,y+v*((90-x)/50)**2,rx,ry)
        g.path(ink,[(100,4),(125,-17,120,31,140,13)],stroke=1.7)
        g.path(ink,[(96,7),(118,12,125,34,137,22)],stroke=1.6)
    elif whale:
        for j in range(5):
            g.path(d,[(78+j*5,15-j),(60+j*5,30,53+j*6,31,31+j*5,32)],stroke=1.4)
        if action in ('jump','spout','swim'):
            for j in range(16):
                q=(t*1.07+j*.121)%1
                x=22+(-1 if j%2 else 1)*(17+5*(j%4))*q**1.7
                y=-55-219*q+206*q*q
                g.dot(l,x,y,1+(1-q)*3,2+(1-q)*4)
    elif shark:
        g.poly(l,[(36,10),(90,9),(72,25),(44,21)])
        for j in range(6):
            g.poly(ink,[(43+j*7,19),(47+j*7,12),(50+j*7,20)])
    else:
        for x in (-32,-5,22):
            g.arc(l,x,1,13,19,-1.55,1.55,3)
    fin=g.at(14,10,angle=sin(t*6.7)*.32)
    fin.path(b if whale else a,[(0,1),(-4,20,-24,43,-61,37),(-40,13,-28,-2,0,1)],1.7)
    fin.line(mix(ink,b,.7),[(-8,7),(-39,29)],2)
    eyes(g,68,-8,t,5.2 if whale else 6)
    if not shark: g.path(ink,[(77,8),(83,16,100,8,106,4)],stroke=2.3)
    for j in range(4):
        q=(t*.61+j*.26)%1
        r=5+q*5
        g.arc(l,117+j*7+q*19,-5-q*106,r,r,width=1.3)


@actor('crane','bird','owl','eagle')
def bird(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    c=l if name=='crane' else a
    if name=='owl':
        wing=sin(t*7)*.62
        for k in (-1,1):
            h=g.at(k*41,9,k,1,wing*k)
            h.path(d,[(0,-33),(25,-39,81,-10,99,48),(40,32,18,50,0,7)],2.3)
            for j in range(4): h.line(b,[(12+10*j,1),(39+14*j,31)],2)
        g.dot(b,0,14,57,66,2.7)
        g.dot(l,3,25,39,46)
        for j in range(4):
            for k in range(-1,2): g.line(b,[(k*17-4,j*11+25),(k*17,j*11+28),(k*17+4,j*11+25)],2.2)
        g.poly(d,[(-54,-32),(-63,-86),(-13,-58),(16,-58),(62,-84),(50,-20)])
        for k in (-1,1):
            g.dot(l,k*22,-25,30,30,2)
            g.dot(a,k*22,-25,17)
            eyes(g,k*22,-25,t,10)
        g.poly(i,[(-8,-10),(8,-10),(1,5)])
        return
    def wing(h,far):
        h.path(d if far else c,[(0,14),(-20,-22,22,-69,-65,-92),(-89,-100,-121,-102,-146,-97),
               (-133,-88),(-142,-84),(-114,-74),(-119,-69),(-95,-64),(-65,-23,-54,3,-33,14)],1.7)
        h.path(i,[(-147,-97),(-94,-91,-79,-79,-66,-63),(-58,-52,-46,-45,-28,-45),
               (-44,-23,-67,-38,-92,-62),(-123,-72),(-113,-75),(-145,-84),(-132,-88)])
        for j in range(4):
            h.line(b,[(-106+j*18,-83+j*6),(-86+j*11,-76+j*7)],1.4)
    flap=sin(t*5.4+.7)
    wing(g.at(4,-3,-.81,.81,angle=-.66*flap),True)
    if name=='crane':
        for j in (0,1):
            g.line(i,[(-44,j*7),(-113,15+j*6+6*flap),(-145,25+j*6+8*flap)],3.8)
    g.poly(i,[(-38,-6),(-109,-19),(-85,1),(-106,16),(-32,16)])
    g.path(c,[(-75,0),(-31,-15,-7,-37,29,-13),(50,-4,66,-35,93,-32),
              (111,-29,114,-12,89,-10),(62,-6,47,18,17,19),(-27,26,-49,14,-75,0)],2.2)
    g.poly(i,[(99,-25),(155,-18),(98,-15)])
    g.poly(a,[(100,-25),(155,-18),(102,-20)])
    g.dot(a if name=='crane' else l,89,-30,11,4)
    eyes(g,95,-23,t,3.1)
    wing(g.at(6,6,1.06,1,angle=.84*flap-.14),False)


@actor('butterfly','bee','dragonfly')
def insect(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    h=g.at(0,0,angle=-.2 if name=='butterfly' else .1)
    flap=.19+.81*(.5+.5*sin(t*(13 if name=='butterfly' else 23)))
    if name=='butterfly':
        for k in (-1,1):
            w=h.at(0,-1,k*flap,1)
            w.path(a,[(1,-4),(24,-66,84,-111,115,-83),(151,-42,81,9,29,14),
                (113,11,102,86,52,81),(30,78,10,54,1,8)],4)
            w.path(i,[(4,1),(48,-28,75,-48,122,-67),(104,-2,75,5,5,11)])
            w.path(l,[(10,-8),(51,-59,77,-75,101,-76),(85,-62,62,-44,10,-8)])
            w.dot(i,57,45,20,23)
            w.dot(b,58,45,13)
            w.dot(l,57,43,5)
            for j in range(5):
                w.dot(l,58+j*13,-14-j*j*2,3.8)
                w.line(i,[(10,11),(21+7*j,53+j*6)],1.35)
            h.path(i,[(0,-21),(k*5,-46,k*15,-63,k*26,-61)],stroke=2.4)
            h.dot(i,k*26,-61,4)
        h.dot(i,0,4,7,44)
        h.dot(i,0,-27,10)
        h.dot(l,3,-30,2.5)
    elif name=='bee':
        for k in (-1,1):
            h.at(0,-22,angle=k*.56*flap-.42).dot(l,0,-40,24,54,2.8)
        h.poly(i,[(-68,-13),(-102,0),(-64,10)])
        h.dot(a,0,0,75,46,3)
        for x in (-37,-9,18):
            h.path(i,[(x,-42),(x+14,-18,x+14,24,x,42),(x-14,43),(x,13,x,-17,x-14,-40)])
        h.dot(a,54,-6,39,37,2.5)
        eyes(h,71,-11,t,7)
        h.arc(i,75,3,10,7,.2,2.7,2.1)
        for k in (-1,1): h.line(i,[(52,-35),(55+16*k,-65)],3.1)
    else:
        for j in range(10): h.dot(a if j%2 else d,-j*13,0,10-j*.47,8-j*.5,1.2)
        for k in (-1,1):
            for j in range(2):
                w=h.at(17-j*22,0,1,k*flap,angle=-k*(.57-j*.91))
                w.dot(l,0,56,14,60,1.8)
                w.line(d,[(0,8),(0,111)],1.5)
        h.dot(b,25,0,23,16,2)
        for k in (-1,1): h.dot(a,43,11*k,11,10,2)


@actor('cat','fox','rabbit','dog','deer','bear','panda','horse')
def animal(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    big=name in ('horse','deer')
    still=action in ('sit','idle','sleep','watch','wave')
    phase=t*(5 if action=='walk' else 9)
    c={'rabbit':l,'panda':l,'bear':b,'deer':b,'horse':d}.get(name,a)
    if color!=g.a: c=color
    if g.p.cfg["light"]=="night" and name in ("horse","bear","deer"): c=mix(c,l,.34)
    if name in ('cat','fox','dog','horse'):
        h=g.at(-44,17,1.2 if name=='fox' else .91,1,angle=.19*sin(t*4.5))
        if name=='cat':
            h.path(i,[(2,0),(-76,10,-36,-88,-97,-56)],stroke=21)
            h.path(c,[(2,0),(-76,10,-36,-88,-97,-56)],stroke=15)
            h.dot(c,-97,-56,7.5)
        else:
            h.path(c if name!='horse' else i,[(7,-12),(-38,-9,-60,-69,-111,-41),(-72,-45,-75,54,7,10)],2)
            if name!='horse':
                h.path(l,[(-79,-44),(-94,-48,-101,-45,-111,-41),(-83,-43,-79,-8,-65,4),(-72,-14),(-58,-9)])
    elif name=='rabbit': g.dot(l,-61,6,22,20,2)
    def leg(k,far):
        shift=phase+(pi if far else 0)+k*.56
        hip=-35 if k==0 else 36
        yy=9 if big else 21
        size=1.27 if big else 1
        mat=mix(c,d,.61) if far else c
        if name=='panda': mat=i
        stride=(0 if still else sin(shift))*(21 if action=='walk' else 36)
        lift=0 if still else max(0,cos(shift))*24
        if action=='jump': stride=(k*2-1)*(22+10*sin(phase*.46))
        knee=hip+stride*.42+(9 if k==0 else -7)
        toe=hip+stride
        points=[(hip,yy),(knee,yy+30*size-lift*.4),(toe,yy+61*size-lift)]
        g.line(i,points,16 if big else 21)
        g.line(mat,points,12 if big else 17)
        for x,y in points[:2]: g.dot(mat,x,y,7 if big else 9)
        if big: g.poly(i,[(toe-7,points[2][1]-4),(toe+4,points[2][1]-4),(toe+12,points[2][1]+5),(toe-7,points[2][1]+5)])
        else: g.dot(l if name in ('cat','fox','rabbit') else mat,toe+4,points[2][1],14,8,2)
    for k in (0,1): leg(k,True)
    g.dot(c,-3,0,68,41,2.6)
    g.path(mix(l,c,.35),[(-46,18),(-8,12,25,21,47,3),(34,41,-14,50,-46,18)])
    for k in (0,1): leg(k,False)
    if big:
        g.poly(c,[(11,-23),(54,-99),(85,-65),(61,16)])
        if name=='horse':
            g.poly(i,[(61,-99),(34,-93),(0,-35),(23,-50),(19,-29),(53,-56)])
        for j in range(4):
            if name=='deer': g.dot(l,-43+j*15,-14+(j%2)*12,3)
    if name in ('cat','dog','fox','rabbit'):
        ribbon(g,37,-22,t,d if c==a else a,14,90)
        g.line(d if c==a else a,[(22,-23),(78,-7)],15)
        g.dot(l,54,-6,7,7,1.8)
    h=g.at(52,-72 if big else -40, .86 if big else 1,angle=.045*sin(phase))
    if name=='rabbit':
        for j in range(2):
            e=h.at(j*28-12,-21,angle=-.55+j*.45+.17*sin(t*6+j))
            e.dot(l,0,-35,15,51,2.4)
            e.dot(mix(a,l,.34),0,-39,7,35)
    elif name in ('bear','panda','dog'):
        for j in (-1,1):
            h.dot(i if name=='panda' else d,j*30,-27,18,18,2)
    else:
        h.poly(c,[(-39,-8),(-41,-64),(-3,-34),(29,-57),(40,-10)],2.3)
        h.poly(mix(d,a,.5),[(-32,-27),(-35,-51),(-12,-30)])
        if name=='deer':
            for j in (0,1):
                q=h.at(-17+j*28,-36)
                q.line(i,[(0,0),(-13,-39),(-38,-62)],6)
                q.line(i,[(-9,-27),(1,-54)],4)
                q.line(i,[(-25,-51),(-26,-78)],5)
    h.dot(c,0,0,46,40,2.2)
    if name=='dog':
        h.at(-31,-17,angle=.23+.31*sin(t*7)).dot(d,0,16,18,32,1.6)
    if name=='fox':
        h.poly(c,[(-49,-15),(12,-16),(70,7),(16,36),(-35,17),(-52,28),(-41,3),(-59,8)])
    if name=='panda':
        h.dot(i,-9,-3,15,13)
        h.dot(i,30,-3,11,12)
        h.dot(l,-6,-4,5)
        h.dot(l,31,-4,4)
    else:
        eyes(h,13,-6,t,5.8)
    h.dot(l,37 if big else 29,14,33 if big else 17,16 if big else 12,1)
    h.dot(i,63 if big else 42,7,6,4)
    h.arc(i,41 if big else 32,15,7,5,0,2.82,1.7)
    if name in ('rabbit','cat','panda'): h.dot(mix(l,a,.47),4,9,9,4)
    if name=='cat':
        for j in (-1,1): h.line(i,[(25,14),(-22,14+j*12)],1.7)
        for j in range(3): h.poly(d,[(-16+j*10,-36),(-8+j*10,-36),(-9+j*10,-21)])


@actor('boat','ship','submarine','plane','paperplane','rocket','ufo','balloon','kite')
def vessel(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    if name in ('boat','ship'):
        h=g.at(0,0,angle=.07*sin(t*3.4))
        h.poly(i,[(-123,-20),(137,-27),(88,16),(-94,16)],2.6)
        h.poly(a,[(-116,-16),(122,-23),(107,-11),(-112,-4)])
        h.line(l,[(-129,-22),(135,-29)],4)
        for j in range(7):
            h.dot(l,-81+24*j,0,4)
        if name=='boat':
            h.line(i,[(-16,-24),(-16,-179)],5)
            h.path(l,[(-21,-164),(-39,-137,-100,-71,-109,-39),(-21,-43)],2.6)
            h.path(a,[(-11,-156),(11,-107,66,-51,100,-46),(-11,-45)],2.4)
            h.poly(mix(l,d,.29),[(-28,-65),(-103,-47),(-25,-50)])
            ribbon(h,-16,-175,t,a,11,52)
            h.line(i,[(126,-28),(-16,-178),(-123,-23)],1.2)
        else:
            h.box(l,-83,-63,143,36,2)
            h.box(a,-58,-91,81,29,2)
            h.box(i,-32,-123,20,31)
            h.box(a,-35,-124,25,8)
            h.line(i,[(43,-62),(43,-124)],3)
            ribbon(h,43,-122,t,a,11,40)
            for j in range(8): h.box(d,-77+j*17,-54,11,13)
            for j in range(7):
                u=(t*.49+j/7)%1
                h.dot(mix(d,l,u*.73),-22-u*107,-135-u*64-7*cos(u*7),5+u*12)
        for j in range(9):
            q=(t*.96+j*.11)%1
            g.path(l,[(-157+q*200,10+q*10),(-145+q*200,7,-130+q*200,19,-93+q*200,13)],stroke=1.7)
        for j in range(13):
            u=(t*1.2+j*.079)%1
            g.dot(l,104+u*47,9-54*u+62*u*u,3.2*(1-u)+.5)
    elif name=='balloon':
        for x in (-1,1):
            g.line(d,[(x*17,90),(x*51,0)],2)
            g.line(d,[(x*14,90),(x*21,12)],1.6)
        g.path(a,[(-19,49),(-165,-90,-51,-154,0,-147),(80,-151,136,-59,20,49)],3.6)
        for j in (1,-1):
            h=g.at(0,0,j,1)
            h.path(l,[(4,47),(27,-20,38,-126,2,-146),(54,-139,77,-64,12,47)],1)
        g.box(i,-20,44,40,9)
        g.dot(l,0,69,6,10+sin(t*8)*5)
        g.dot(a,0,73,3,8)
        g.poly(d,[(-28,82),(28,82),(20,114),(-21,114)],2)
        g.box(a,-28,83,56,9)
        for y in (96,103,110): g.line(b,[(-20,y),(20,y)],2)
    elif name=='kite':
        g.path(i,[(0,52),(-57,108,-69,12+sin(t*4)*16,-130,116)],stroke=1.6)
        for k in range(4):
            h=g.at(-24-k*26,69+14*sin(k*1.6-t*4),angle=sin(t*4+k)*.5)
            h.poly(a if k%2 else l,[(-10,-10),(12,8),(10,-8),(-10,11)],1)
        g.poly(l,[(-73,-30),(0,-109),(76,-30),(0,66)],2.8)
        g.poly(a,[(0,-109),(0,-30),(-73,-30)])
        g.poly(a,[(0,66),(0,-30),(76,-30)])
        g.line(i,[(-73,-30),(76,-30)],2)
        g.line(i,[(0,-109),(0,66)],2)
        g.path(i,[(0,-29),(72,39,54,156,11,332)],stroke=1.2)
    elif name=='paperplane':
        g.poly(l,[(-127,-49),(143,-11),(-41,27),(-81,59),(-73,14)],2.3)
        g.poly(mix(d,l,.47),[(-73,14),(-81,59),(-43,26),(143,-11)],1.3)
        g.poly(a,[(-125,1),(-41,27),(143,-11)],1.7)
        g.line(i,[(-73,14),(143,-11)],1.5)
        for j in range(6):
            q=(t*.9+j/6)%1
            g.line(l,[(-121-149*q,4+25*sin(q*3.6)),(-107-149*q,1+25*sin(q*3.6))],1.9)
    elif name=='ufo':
        g.poly(mix(b,l,.38),[(-46,13),(46,13),(128,208),(-125,208)])
        g.dot(b,0,-21,62,60,3.2)
        g.arc(l,0,-21,54,53,3.55,4.37,5)
        g.dot(i,2,-30,24,23)
        g.dot(a,-5,-33,6,8)
        g.dot(a,13,-33,6,8)
        g.dot(d,0,0,127,32,3.5)
        g.dot(a,0,-4,125,17,2.5)
        for j in range(7):
            x=-108+((t*55+j*31)%216)
            g.dot(l,x,-3+6*cos(x*.013),5)
        for j in range(9):
            q=(t*.51+j*.11)%1
            g.star(l,sin(j*17)*60,193-q*162,4)
    elif name=='submarine':
        g.line(i,[(4,-35),(4,-82),(24,-82)],11)
        g.line(l,[(4,-35),(4,-82),(24,-82)],7)
        g.box(d,-21,-64,52,24,2)
        g.poly(d,[(-82,0),(-134,-37),(-134,37)],2)
        g.dot(a,0,0,113,47,3.2)
        g.path(mix(d,a,.48),[(-107,13),(-43,33,51,33,107,9),(89,59,-77,65,-107,13)])
        for j in range(4):
            x=-55+j*37
            g.dot(l,x,-6,15,15,2.4)
            g.dot(d,x,-6,11)
            g.dot(l,x+4,-10,3)
        g.dot(l,102,0,7,13)
        g.dot(l,-143,0,6,5+25*abs(sin(t*12)))
    elif name=='plane':
        g.poly(a,[(-101,-4),(-126,-57),(-105,-57),(-56,-7),(0,-14),(-45,-87),(-16,-85),(49,-13)],2.5)
        g.path(l,[(-130,4),(-78,-11,50,-35,85,-18),(130,1,122,14,81,20),(-20,31,-118,13,-130,4)],2.6)
        g.line(a,[(-94,3),(108,3)],4)
        g.poly(a,[(8,6),(-62,87),(-24,87),(63,6)],2.6)
        g.poly(d,[(56,-20),(82,-18),(98,-7),(62,-6)])
        for j in range(6): g.dot(d,-33+j*14,-7,4)
        g.line(i,[(122,-7),(122,16)],4)
        g.dot(i,122,5,3,5+abs(sin(t*18))*42)
        g.dot(a,121,5,6)
    else:
        g.poly(a,[(-81,-23),(-122,-67),(-60,-56),(-17,-24)],2.8)
        g.poly(a,[(-81,23),(-122,67),(-60,56),(-17,24)],2.8)
        for j in range(3):
            length=113-j*22+sin(21*t+j)*16
            r=23-j*6
            g.path([a,l,(255,255,255)][j],[(-82,-r),(-130,-r-4,-154,0,-85-length,0),(-133,9,-139,r+3,-86,r)])
        g.box(i,-104,-24,36,49,2)
        g.path(l,[(-83,-27),(-41,-49,67,-48,117,0),(70,51,-45,49,-83,27)],3)
        g.path(a,[(51,-33),(80,-24,100,-14,117,0),(94,18,65,30,51,32)],2)
        g.dot(i,10,-1,24)
        g.dot(b,10,-1,18)
        g.dot(l,17,-8,6)
        g.poly(a,[(-92,-5),(-27,-3),(-80,7)],1.6)


@actor('car','train','truck','bike','scooter','motorbike')
def wheels(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    moving=0 if action in ('idle','stop','park') else t
    def wheel(x,y,r):
        h=g.at(x,y,angle=moving*7.5)
        h.dot(i,0,0,r,r,1.7)
        h.dot(l,0,0,r*.67)
        h.dot(d,0,0,r*.53)
        for j in range(6):
            q=j*tau/6
            h.line(l,[(0,0),(.56*r*cos(q),.56*r*sin(q))],2)
        h.dot(a,0,0,r*.21)
    if name=='train':
        g.at(-250,0).box(d,-108,-81,235,115,3)
        g.box(i,-179,12,67,13)
        g.box(l,-359,-68,232,61)
        for j in range(6): g.box(d,-353+j*38,-60,31,41)
        g.box(a,-361,-6,235,9)
        g.path(l,[(-110,-83),(23,-83),(74,-84,109,-24,146,-8),(168,1,157,34,131,34),(-110,34)],3)
        g.poly(a,[(-110,-7),(148,-7),(157,5),(-110,5)])
        g.path(i,[(29,-74),(75,-79,100,-21,120,-18),(35,-18)],2)
        g.poly(b,[(39,-67),(66,-67),(103,-25),(40,-25)])
        for j in range(3): g.box(d,-103+j*43,-66,36,45,1.3)
        for x in (-283,-171,-63,92): wheel(x,34,19)
        g.dot(l,139,10,12,6,1)
        g.line(i,[(-100,-82),(-65,-109),(-26,-82)],3)
        g.line(i,[(-93,-109),(-43,-109)],3)
    elif name in ('bike','motorbike','scooter'):
        cycle=name=='bike'
        for x in (-67,72):
            if cycle:
                g.arc(i,x,18,38,38,width=6)
                for j in range(8):
                    q=j*pi/4+moving*7
                    g.line(d,[(x,18),(x+36*cos(q),18+36*sin(q))],1.6)
            else: wheel(x,21,34)
        g.line(i,[(-67,18),(-25,-36),(0,19),(-67,18),(43,-37),(-23,-37)],8)
        g.line(a,[(-67,18),(-25,-36),(0,19),(-67,18),(43,-37),(-23,-37)],4)
        g.line(i,[(72,21),(36,-58),(23,-60)],6)
        if not cycle:
            g.poly(a,[(-101,-16),(-34,-24),(23,-42),(70,-40),(92,-17),(34,-8),(17,23),(-22,18),(-54,-5)],3)
            g.dot(l,70,-32,9,7,1.7)
        g.dot(i,-32,-37,25,7)
        h=g.at(-30,-50,.81,angle=.13)
        h.line(i,[(0,0),(36,26),(23+20*sin(moving*6),66+17*cos(moving*6))],22)
        h.poly(d,[(-21,-6),(-18,-52),(12,-72),(39,-63),(18,-31),(23,4)],3)
        h.line(a,[(16,-56),(49,-18),(77,-26)],15)
        h.dot(l,77,-26,7)
        h.dot(l,26,-83,22,26,2)
        eyes(h,42,-87,t,3.2)
        h.path(a,[(2,-77),(-10,-123,44,-133,53,-91),(24,-95),(11,-68)],2)
        ribbon(h,12,-61,t,a,13,137)
    else:
        if name=='truck':
            g.box(d,-124,-92,144,111,2.6)
            for j in range(7): g.box(b,-118+j*19,-89,7,93)
            g.poly(a,[(20,-62),(78,-62),(107,-13),(127,-4),(127,28),(20,28)],2.4)
            g.poly(l,[(35,-54),(73,-54),(94,-17),(35,-17)])
        else:
            g.path(a,[(-130,18),(-135,-19,-104,-17,-75,-29),(-36,-76,26,-76,78,-24),
                       (125,-17,135,-8,132,26),(-126,26)],3.1)
            g.path(d,[(-65,-23),(-40,-64,26,-69,62,-24)],2.3)
            g.poly(l,[(-56,-27),(-37,-47),(-14,-53),(-14,-27)])
            g.poly(b,[(-6,-53),(20,-50),(49,-27),(-5,-27)])
            g.line(i,[(-9,-22),(-9,22)],2)
            g.line(l,[(2,-9),(18,-9)],3)
            g.line(mix(l,a,.5),[(-115,-8),(-19,-13)],3)
        g.box(i,-127,19,260,11)
        for x in (-75,78): wheel(x,24,30)
        g.dot(l,117,-2,12,7,1.4)
        g.box(l,-129,5,16,7)
    for j in range(8):
        q=(moving+j*.131)%1
        g.line(l,[(-118-120*q,8*j),(-99-87*q,8*j)],1.5)


@actor('runner','girl','boy','skater','ninja','mage','knight','astronaut','robot','mech','dancer','traveler')
def human(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    metal=name in ('robot','mech')
    armor=name in ('knight','astronaut','mech')
    ninja=name=='ninja'
    umbrella=action=='umbrella'
    dance=action=='dance' or name=='dancer'
    skate=name=='skater'
    idle=action in ('wave','watch','idle','cast','stand','spin')
    run=action in ('run','jump','dash','fly')
    phase=t*(10.8 if run else 5.5)
    c=cos(phase)
    suit=l if armor else (d if ninja else a)
    feet=98
    if skate:
        g.line(i,[(-77,89),(-50,98),(63,98),(87,85)],7)
        g.line(a,[(-75,87),(-51,96),(63,96),(86,83)],3)
        for x in (-43,49): g.dot(l,x,106,8,8,1.9)
        feet=90
    def limb(points,shade,r=8,hand=False):
        g.line(i,points,r*2+4)
        g.line(shade,points,r*2)
        for k,(x,y) in enumerate(points):
            h=k==len(points)-1 and hand
            g.dot(l if h else shade,x,y,r,r,1.6 if k or metal else 0)
            if (metal or armor) and k==1: g.dot(a,x,y,r*.56,r*.56,1.7)
    if name in ('ninja','mage','knight','traveler','runner','mech'):
        ribbon(g,0,-51,t,a if suit!=a else d,25 if name in ('knight','mage') else 14,138)
    def leg(k):
        xx=k*12
        swing=k*sin(phase)
        toe_x=xx+swing*(44 if run else 24)
        toe_y=feet-max(0,k*c)*(38 if run else 13)
        if skate: toe_x,toe_y=k*39,feet
        elif idle: toe_x,toe_y=k*25,feet
        elif action=='jump': toe_x,toe_y=k*52,feet-23-k*16
        elif dance: toe_x,toe_y=k*34+17*sin(phase),feet-max(0,k*c)*42
        elif action=='fly': toe_x,toe_y=-67+k*23,feet*.5+k*18
        mx=(xx+toe_x)*.5+max(5,(feet-toe_y)*.78)
        my=(toe_y+18)*.5
        limb([(xx,12),(mx,my),(toe_x,toe_y-9)],d if k<0 else (b if armor else i),11 if armor else 9)
        g.poly(i,[(toe_x-12,toe_y-17),(toe_x+5,toe_y-17),(toe_x+22,toe_y-7),(toe_x+22,toe_y),(toe_x-12,toe_y)])
        g.line(l,[(toe_x-11,toe_y-2),(toe_x+21,toe_y-2)],2.4)
    leg(-1)
    leg(1)
    lean=13 if run or skate else (8*sin(phase) if dance else 0)
    if dance:
        g.poly(b,[(-22,-11),(19,-10),(59,33+12*c),(-6,48),(-62,37-12*c)],2.3)
    if name=='astronaut' or name=='traveler':
        g.box(d,lean-46,-51,39,65,3)
        g.box(a,lean-44,-43,18,36)
    def arm(k):
        sx=lean+k*19
        wrist=(sx-k*c*46,-6+22*k*sin(phase))
        elbow=(sx-k*c*25,-17)
        if idle or umbrella: elbow,wrist=(sx+k*8,-16),(sx+k*12,9)
        if dance:
            elbow=(sx+k*32,-40+k*27*c)
            wrist=(sx+k*58,-59+k*42*c)
        if action=='jump' or (action=='wave' and k==1):
            elbow=(sx+k*26,-62)
            wrist=(sx+k*(32+14*sin(t*8)),-96)
        if skate: elbow,wrist=(sx+k*35,-22+k*9*c),(sx+k*60,-35+k*20*c)
        if action=='fly': elbow,wrist=(sx+32,-67),(sx+62,-94)
        if (name in ('knight','mage','ninja') or action=='cast') and k==1:
            elbow,wrist=(sx+12,-14),(sx+40,-33+15*cos(t*4))
            h=g.at(*wrist,angle=.42*sin(t*4)+.32)
            if name=='mage' or action=='cast':
                h.line(i,[(0,67),(0,-74)],5)
                h.dot(l,0,-80,12,12,2)
                for j in range(8):
                    q=t*2+j*pi*.25
                    h.star(a,28*cos(q),-80+23*sin(q),5+.7*cos(q*5))
            else:
                h.line(i,[(0,24),(0,-14)],7)
                h.line(a,[(-14,-14),(15,-14)],5)
                h.poly(l,[(-5,-14),(-4,-115),(6,-138),(5,-14)],1.7)
        if umbrella and k==1:
            elbow,wrist=(41,-12),(47,-36)
            g.path(i,[(47,-173),(47,-9),(46,8,25,9,27,-6)],stroke=4)
            g.path(a,[(-76,-122),(-48,-207,117,-206,147,-122),
                     (125,-135,98,-135,74,-122),(45,-135,11,-135,-7,-122),(-34,-135,-54,-135,-76,-122)],2.7)
            g.path(l,[(-7,-122),(-1,-163,21,-181,39,-184),(58,-168,71,-145,74,-122),(57,-136,13,-135,-7,-122)])
        limb([(sx,-44),elbow,wrist],mix(suit,d,.4) if k<0 else suit,10 if armor else 8,True)
    arm(-1)
    wide=36 if name=='mech' else 25
    g.poly(suit,[(-25,12),(-wide+lean,-48),(lean-14,-59),(lean+17,-59),(lean+wide,-45),(26,15)],2.8)
    g.poly(mix(suit,d,.36),[(-24,10),(-wide+lean,-45),(lean-8,-37),(-7,13)])
    g.line(i,[(-24,4),(24,4)],6.4)
    g.box(a,-4,1,9,7,1)
    if armor or metal:
        g.poly(d,[(lean-22,-42),(lean+25,-40),(lean+12,-14),(lean-6,-16)],2.2)
        g.dot(a,lean+5,-30,7,7,1.7)
        g.dot(l,lean+7,-32,2.7)
    arm(1)
    h=g.at(lean+4,-79,1.21 if g.sid=='G02' else 1,angle=.046*c)
    if metal:
        if name=='robot':
            h.line(i,[(0,-20),(0,-48)],3)
            h.dot(a,0,-49,7,7,2)
        else:
            for k in (-1,1):
                h.poly(a,[(0,-6),(k*45,-58),(k*25,-6)],2.3)
        h.poly(l,[(-29,-20),(-16,-30),(21,-28),(33,-14),(29,15),(18,26),(-26,22)],2.7)
        h.box(i,-19,-13,49,25,2)
        for x in (-5,20): h.dot(a,x,-2,4,8 if (t%.9)>.07 else 2)
        h.box(d,-33,-6,12,19,2.1)
    elif name=='astronaut':
        h.dot(l,0,0,34,35,2.6)
        h.dot(i,9,-1,26,25,2.6)
        h.arc(a,10,0,21,21,3.75,5.08,4)
        h.dot(l,20,-17,4)
    else:
        h.dot(l,3,0,24,27,2.4)
        h.poly(l,[(18,-9),(31,5),(21,8)])
        if name in ('girl','dancer'):
            h.path(d,[(-16,-21),(-73,-56,-60,17,-105,8+9*c),(-50,32,-41,-1,-14,-4)],2.4)
        h.path(i,[(-20,19),(-52,-19,-16,-50,16,-28),(37,-22,29,-11,37,-8),(12,-11),(12,-5),(-9,-14),(-11,12)])
        if ninja or name=='knight':
            h.poly(d,[(-23,5),(30,5),(21,25),(-15,24)],1.5)
            h.line(a,[(-28,-14),(24,-14)],6)
        if name=='mage':
            h.poly(d,[(-53,-22),(-21,-34),(-9,-93),(16,-56),(23,-34),(59,-24)],2.7)
            h.line(a,[(-22,-36),(20,-36)],6)
        eyes(h,17,-2,t,3.6)
        h.dot(l,-11,4,6,7,1.4)


@actor('dragon','serpent')
def dragon(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    points=[]
    for j in range(35):
        q=j/34
        x=-174+q*264
        y=45*sin(7*q-t*4)*(1.32-q*.65)+26*(1-q)
        points.append((x,y))
    for j,(x,y) in enumerate(points):
        r=4+j*.65
        g.poly(a,[(x-4,y),(x-r*.8,y-r*1.73),(x+8,y-r*.4)],1.3)
        g.dot(b if j%2 else mix(b,d,.21),x,y,r,r,1.2)
        g.arc(l,x+2,y+4,r*.68,r*.68,.25,2.42,2)
    h=g.at(*points[-1], angle=.15*sin(t*4))
    for j in range(2):
        h.line(i,[(-12+j*23,-13),(-33+j*25,-56),(-61+j*27,-74)],7)
        h.line(l,[(-12+j*23,-13),(-33+j*25,-56),(-61+j*27,-74)],4)
    h.poly(a,[(-7,-35),(-55,-60),(-39,-21),(-79,-32),(-47,-2),(-54,28),(0,7)])
    h.path(b,[(-23,19),(-63,-36,12,-59,25,-16),(74,-16,73,21,39,24),(-6,20)],3.2)
    h.poly(i,[(13,9),(71,9),(31,25)])
    h.poly(l,[(26,9),(35,9),(28,19)])
    h.dot(l,4,-12,12,11,1.8)
    eyes(h,9,-12,t,5)
    h.dot(i,52,-5,4)
    h.path(l,[(41,6),(94,47,63,75,-8,43)],stroke=2.7)
    if action=='fire':
        h.path(a,[(55,13),(110,-5,124,15,147,-9+18*sin(t*11)),(117,47,76,26,55,13)])
        h.poly(l,[(55,13),(126,12),(89,21)])


@actor('flower','tree','mushroom','fireworks','planet','windmill','lantern','lighthouse','sun')
def landmark(g,t,name,color,action):
    i,d,b,l,a=g.i,g.d,g.b,g.l,color
    if name=='fireworks':
        for j in range(4):
            q=(t*.54+j*.28)%1
            x,y=[(0,0),(-130,30),(96,27),(-53,-56)][j]
            c=[a,l,b,l][j]
            if q<.24:
                g.line(c,[(x,y+270-1110*q),(x,y+320-1110*q)],3.2)
                continue
            u=(q-.24)/.76
            for k in range(21):
                ang=tau*k/21
                r=(1-(1-u)**3)*(68+(k%3)*22)
                xx=x+r*cos(ang)
                yy=y+r*sin(ang)+64*u*u
                g.line(c,[(xx,yy),(xx-18*cos(ang)*(1-u),yy-18*sin(ang)*(1-u))],2.7*(1-u)+.5)
                g.star(c,xx,yy,(1-u)*6)
    elif name in ('planet','sun'):
        h=g.at(0,0,angle=-.3)
        h.dot(a,0,0,84,84,2.3)
        if name=='sun':
            for j in range(18):
                q=t*.53+j*tau/18
                h.line(a,[(r*cos(q),r*sin(q)) for r in (92,117)],6)
        else:
            for j in range(10):
                y=j*15-69
                x=sqrt(84**2-y*y)
                h.line(mix(a,l,.42),[(-x,y),(x,y)],4+j%3)
                u=(t*.21+j*.27)%1
                h.dot(d,(2*u-1)*x*.86,y,8,5)
            h.arc(l,0,0,155,35,0,pi,10)
            h.arc(d,0,0,161,42,0,pi,3)
            q=t*2
            h.dot(l,141*cos(q),121*sin(q),12,12,1.6)
    elif name=='lantern':
        g.line(i,[(0,-74),(0,-131)],3)
        g.dot(a,0,0,68,84,2.7)
        for k in (1,2,3): g.arc(mix(d,a,.46),0,0,k*19,82,width=2)
        g.dot(mix(l,a,.28+.16*sin(t*8)),0,0,17,48)
        for k in (-1,1): g.box(d,-36,78*k-7,72,14,2)
        for j in range(7): g.line(a,[(j*2-6,84),(j*3-9+13*sin(t*4),131)],3)
    elif name in ('windmill','lighthouse'):
        g.poly(l,[(-69,108),(-33,-97),(29,-97),(68,108)],2.4)
        g.poly(mix(b,l,.4),[(-66,107),(-32,-96),(-7,-96),(-14,107)])
        g.box(i,-13,62,34,46)
        if name=='lighthouse':
            g.box(d,-46,-103,92,11,2)
            g.box(l,-31,-139,62,36,2)
            g.poly(a,[(-43,-139),(0,-164),(42,-139)],2.2)
            for j in (0,1): g.box(a,-38-j*14,-66+j*81,76+j*28,29,1.2)
            sign=cos(t*1.44)
            g.poly(mix(b,l,.45),[(0,-123),(sign*540,-211),(sign*540,-31),(0,-112)])
            g.dot(l,0,-119,14)
        else:
            g.poly(a,[(-47,-87),(-3,-139),(45,-87)],2.4)
            for j in range(4):
                w=g.at(0,-54,angle=t*1.9+j*pi/2)
                w.poly(a,[(0,-20),(3,-122),(32,-136),(20,-41)],2)
                w.line(i,[(0,0),(0,-134)],5)
                for y in range(-111,-53,12): w.box(l,5,y,15,3)
            g.dot(l,0,-54,12,12,2)
    elif name=='mushroom':
        g.path(l,[(-28,96),(-46,45,-13,-5,-17,-35),(18,-32),(23,29,57,83,28,96)],3)
        g.path(a,[(-105,0),(-94,-110,79,-134,103,0),(64,24,-57,24,-105,0)],3)
        for x,y,r in [(-50,-22,16),(-7,-62,15),(31,-25,18),(62,-46,7)]: g.dot(l,x,y,r)
        eyes(g,3,46,t,5)
        eyes(g,22,46,t,5)
    elif name=='tree':
        g.poly(d,[(-41,105),(-13,81),(-2,-93),(7,-64),(18,87),(44,105)],2)
        for j in range(15):
            q=j*tau/15
            x=81*cos(q)+sin(t*2+j)*5
            y=-54+57*sin(q)
            g.line(d,[(0,25),(x*.47,y*.85),(x,y)],5)
            g.dot(mix(b,a,.44+.36*sin(j*.7)),x,y,36+6*cos(t+j),32,1.2)
        g.dot(b,0,-63,59,57)
    else:
        size=.29+.71*min(1,t*.69) if action in ('bloom','grow') else 1
        x=sin(t*2.3)*14
        y=36-69*size
        g.path(d,[(0,110),(-19,29,x,20,x,y)],stroke=8)
        for k in (-1,1):
            h=g.at(0,85,k*.96,1)
            h.path(b,[(0,0),(15,-45,65,-14,78,-48),(65,-4,21,-7,0,0)],2)
        h=g.at(x,y,size,angle=sin(t*2)*.12)
        for j in range(12):
            w=h.at(0,0,angle=j*tau/12)
            w.dot(a if j%2 else mix(a,l,.42),0,47,19,48,1.3)
            w.line(l,[(0,30),(0,63)],1.1)
        h.dot(i,0,0,32)
        for j in range(54):
            q=j*2.39996
            h.dot(l,3.72*sqrt(j)*cos(q),3.72*sqrt(j)*sin(q),1.8)
