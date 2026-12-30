"""Layered environments drawn from geometry, independent of the chosen cast."""
from math import cos, sin, pi, tau, exp, floor
from random import Random
from brush import Brush, mix

WATER = {'sea', 'lake', 'river', 'harbor'}
URBAN = {'city', 'street', 'harbor', 'rooftop'}
WILD = {'forest', 'mountains', 'meadow', 'lake', 'river', 'snow', 'bamboo', 'canyon'}
BACKDROPS = tuple(sorted(WATER | URBAN | WILD | {'desert', 'sky', 'space', 'underwater', 'studio', 'paper', 'garden'}))


def scatter(w, pitch, dx, seed):
    # Use a stable world coordinate for each object, including objects entering at an edge.
    for j in range(floor((dx-2*pitch)/pitch), floor((w+dx+2*pitch)/pitch)+1):
        yield j*pitch-dx, Random(200000 + j*97 + 1013*seed)


def hill(p, x0, x1, ground, high, c, seed, dx, sharp=False):
    k = 17 if p.flat or sharp else 72
    step = (x1-x0)/k
    points=[]
    for j in range(k+1):
        x=x0+j*step
        v=(x+dx+seed*612)*.006
        y=ground-high*(.43+.24*cos(v*1.3)+.18*sin(3.3*v)+.12*cos(v*4.9)+.03*sin(14*v))
        if sharp:
            y-=high*.15*abs(sin(v*8))
        points.append((x,y))
    p.poly(c,[(x0,590),*points,(x1,590)])
    if p.p.mode=='facets' or sharp:
        for j in range(0,k-1,2):
            x, y = points[j+1]
            p.poly(mix(c,p.l,.14),[points[j],(x,y),(x-25,ground+20)])
    if p.sid in ('E01','I09','I10','B07','H01','E10'):
        p.line(mix(c,p.i,.4),points,1.3)
        p.line(mix(c,p.l,.22),[(x,y+5+2*sin(x*.1)) for x,y in points],1)


def fir(p,x,y,size,col):
    p.box(col,x-size*.022,y-size,size*.044,size)
    for k in range(3):
        a=y-size*(1-.2*k)
        s=size*(.15+.045*k)
        p.poly(col,[(x,a),(x-s,a+size*.48),(x,a+size*.42),(x+s,a+size*.48)])


def cloud(p,x,y,s,c):
    b=p.at(x,y,s)
    b.path(c,[(-87,9),(-83,1,-65,-6,-42,-5),(-33,-27,-8,-29,7,-14),
              (25,-59,80,-25,66,-3),(87,-4,99,-1,104,9)],.45 if p.sid in ('A03','G04','G01') else 0)
    b.box(c,-44,14,91,2)
    b.box(c,-107,4,44,2)


def moon(p, w, light, t, scroll, sky):
    low=light=='sunset'
    sx, sy = w*.73-scroll*.04, 215 if low else 122
    radius=min(w*.113, 88 if low else 59)
    color = mix(p.l, (255,254,226), .33)
    if p.sid=='I09': color=p.a
    for k in range(4,0,-1):
        if p.p.mode in ('glow','film','grain'):
            p.dot(mix(sky,color,.06*(5-k)),sx,sy,radius*(1+k*.25))
    p.dot(color,sx,sy,radius)
    if light=='night' and p.sid in ('D01','B08','J10','G06','D09','E09'):
        p.dot(sky,sx+radius*.42,sy-radius*.27,radius*.9)
    if low and p.sid[0] in 'BCDF':
        for j in range(4):
            p.box(mix(p.b,p.l,.07),sx-radius,sy+radius*(.27+.14*j),radius*2,2+j)
    if p.sid in ('B10','H09','I10','F10','J06'):
        for r in [1.25,1.33,1.81]:
            p.arc(p.a,sx,sy,radius*r,radius*r,0,tau,1.7)
        for j in range(28):
            a=tau*j/28+t*.08
            p.line(p.a,[(sx+radius*cos(a)*r,sy+radius*sin(a)*r) for r in (1.35,1.65 if j%7==0 else 1.48)],1.4)


def stars(p,w,t,dx,seed,amount=105):
    for x,r in scatter(w, w/amount, .022*dx, 44+seed):
        y=r.random()*539
        flicker=sin(t*2.2+x*.144)
        size=r.uniform(.4,1.6)+.4*flicker
        c=mix(p.l,p.b,.24+.24*flicker)
        if r.random()<.07: p.star(c,x,y,size*3.4)
        else: p.dot(c,x,y,size)


def skyline(p,w,t,dx,level,night,seed):
    for j,(pitch,base,color) in enumerate([(38,302,mix(p.b,p.l,.18)),(67,339,p.d),(109,390,mix(p.i,p.d,.34))]):
        if night: color=mix(p.i,p.b,[.5,.26,.1][j])
        for x,r in scatter(w,pitch,dx*(.09+j*.18),seed+j*31):
            h = r.uniform(63,213-j*10)
            y,ww = base-h+j*4, pitch*r.uniform(.78,1.17)
            p.box(color,x,y,ww,base-y+40)
            p.box(mix(color,p.i,.28),x+ww*.74,y,ww*.26,base-y+40)
            roof=r.random()
            if roof<.36:
                p.box(color,x+ww*.2,y-16,ww*.5,17)
                p.line(color,[(x+ww*.42,y-16),(x+ww*.42,y-43)],2)
                if night: p.dot(p.a,x+ww*.42,y-43,1.8)
            if j==2 and roof>.55:
                p.poly(color,[(x-6,y),(x+ww*.5,y-37),(x+ww+5,y)])
                p.box(mix(color,p.l,.25),x,y,ww,4)
            if j:
                for row in range(4):
                    for col in range(3+j):
                        if r.random()>.73: continue
                        xc,yc=x+6+col*ww*.145,y+10+row*18
                        if night and r.random()>.58:
                            cc=mix(p.l,p.a,r.random()*.6)
                        else: cc=mix(color,p.b,.35) if night else mix(color,p.l,.32)
                        p.box(cc,xc,yc,ww*.083,8+(3 if j==2 else 0))
            if j==2 and level=='street':
                p.box(p.i,x,315,ww,66)
                p.box(mix(p.a,p.d,.32),x+4,319,ww-12,47)
                for col in range(3):
                    p.box(p.d,x+6+col*ww/3,317,3,56)
                p.poly(mix(p.i,p.a,.55),[(x,310),(x+ww,310),(x+ww+5,321),(x-6,321)])
                p.line(p.l,[(x,321),(x+ww,321)],1)
    if level in ('street','city','rooftop'):
        p.box(mix(p.i,p.d,.25),-10,379,w+20,170)
        p.box(p.b,-10,378,w+20,5)
        if level=='rooftop':
            for x,r in scatter(w,59,dx*.85,40):
                p.box(p.i,x,316,5,66)
            p.box(p.i,-5,314,w+10,6)
            p.box(p.l,-5,313,w+10,1.4)
        for x,r in scatter(w,143,dx,seed):
            p.poly(mix(p.d,p.l,.58),[(x,465),(x+70,465),(x+81,472),(x+4,472)])
            if night:
                for j in range(5):
                    y=r.uniform(388,525)
                    p.box(mix(p.d,p.a,r.uniform(.09,.35)),x+r.uniform(0,52),y,r.uniform(15,73),r.uniform(1,4))


def water(p,w,t,dx,seed,light,horizon=324):
    color=mix(p.d,p.b,.34 if light=='night' else .75)
    if p.sid in ('A04','B06','G07','J02'): color=mix(p.a,p.d,.12)
    p.p.gradient([(horizon,mix(color,p.l,.22)),(435,color),(550,mix(color,p.i,.53))])
    p.box(mix(p.l,color,.4),-5,horizon,w+10,1.9)
    for z in range(5):
        y=horizon+16+z*44
        pts=[(x,y+sin(x*.024+z+t*(1+z*.16))*(z+2)+cos(x*.047-t)*1.8) for x in range(-35,int(w)+42,12)]
        c=mix(color,p.i,.12+z*.077)
        p.poly(c,[*pts,(w+20,548),(-30,548)])
        p.line(mix(c,p.l,.25),pts,1.6)
    r=Random(seed+702)
    for j in range(127):
        q=r.random()
        y=horizon+4+q*q*(542-horizon)
        x=(r.random()*(w+80)-dx*(.04+.25*q)+cos(q*10+t)*7)%(w+80)-40
        half=r.uniform(3,22)*(1+q)
        ref=abs(x-w*.73)<(24+q*80)
        c=mix(color,p.l,.72 if ref else r.uniform(.14,.42))
        p.box(c,x-half,y+sin(j+t*1.8)*(1+q*2),half*(1.35+.65*sin(j*2+t)),.7+q*2.3)


def rays(p,w,t):
    for j in range(9):
        x=w*(.27+j*.09)+sin(j+t*.5)*9
        c=mix(p.b,p.l,.08+.05*(1+sin(j*5.27+t)))
        p.poly(c,[(x,-6),(x+7+12*cos(j),-6),(x-163,277),(x-200,310)])


def environment(stage,shot,t,dx,seed):
    p=Brush(stage)
    w=p.p.width
    bg=shot['world']
    light=shot.get('light') or stage.cfg['light']
    night=light=='night'
    top,low={'day':(mix(p.b,p.l,.22),mix(p.l,(255,255,255),.24)),
             'night':(p.i,mix(p.d,p.b,.42)),
             'sunset':(mix(p.b,p.d,.36),mix(p.l,p.a,.3)),
             'mist':(mix(p.b,p.l,.58),p.l)}[light]
    if bg in ('space','underwater'): top,low=p.i,p.b
    if bg=='paper' or p.sid in ('I04','I09','A06') and bg not in ('space','underwater'):
        top,low=mix(p.l,(255,255,255),.53),p.l
    stage.gradient([(0,top),(312,low),(540,p.d)])
    if bg=='paper':
        stage.gradient([(0,top),(540,low)])
        return
    if bg=='studio':
        for j in range(8,0,-1):
            r=44*j
            p.dot(mix(p.b,p.l,.13+(8-j)*.087),w*.53,245,r)
        p.box(p.d,0,418,w,126)
        return
    if bg=='underwater':
        stage.gradient([(0,mix(p.l,p.b,.53)),(250,p.b),(540,p.i)])
        rays(p,w,t)
        for j in range(9):
            p.line(mix(p.l,p.b,.24+j*.054),[(x,5+j*4+sin(x*.034+t+j)*4) for x in range(-5,int(w)+14,10)],1.45)
        for j in range(3):
            hill(p,-20,w+20,557-j*9,180-j*32,mix(p.d,p.i,j*.4),seed+j,dx*(.17+.1*j))
        for x,r in scatter(w,68,dx*.58,seed+23):
            for j in range(4):
                h=r.uniform(33,154)
                u=x+j*10
                s=sin(t*1.2+u)*17
                p.path(mix(p.d,p.b,j*.15),[(u,552),(u-20,500,u+19+s,522-h,u+s,534-h),
                    (u+24+s,538-h,u-2,510,u+18,552)])
        return
    if night or bg=='space': stars(p,w,t,dx,seed)
    if p.sid=='J10' and bg!='underwater':
        for k in range(14):
            points=[(x,92+k*5+54*sin(x*.008+t*.65)+40*cos(x*.015-k*.09-t*.3)) for x in range(-12,int(w)+24,8)]
            p.line(mix(top,p.a,.18+.72*sin(pi*k/14)**2),points,9)
    main={a['kind'] for a in shot.get('actors',[])}
    if bg=='space' and 'planet' in main: return
    if bg=='space':
        x,y=w*.76-dx*.04,113
        g=p.at(x,y, min(1,w/650),angle=-.31)
        g.arc(p.l,0,0,145,24,pi,tau,5)
        g.dot(mix(p.b,p.a,.38),0,0,71)
        g.path(p.b,[(-48,-51),(-10,-75,50,-43,36,4),(31,41,2,65,-28,64),(60,94,116,-54,12,-70),(-20,-76,-36,-63,-48,-51)])
        g.arc(p.l,0,0,145,24,0,pi,5)
        g.arc(p.a,0,0,129,20,0,pi,1)
        for j in range(3):
            xx=(w+290-((t*183+j*330)%(w+460)))
            yy=43+j*172+((t*183+j*330)%(w+460))*.13
            p.poly(p.l,[(xx,yy),(xx+86,yy-11),(xx+8,yy+2)])
        return
    if 'sun' not in main: moon(p,w,light,t,dx,mix(top,low,.42))
    for j in range(2):
        for x,r in scatter(w,320,dx*.055+t*(4+j*5),seed+j+11):
            y=r.uniform(52,192)+j*41
            cloud(p,x+r.uniform(-27,76),y,r.uniform(.32,1.13),
                  mix(top,low,.43+j*.18) if night else mix(low,p.l,.5+j*.28))
    if bg=='sky':
        stage.gradient([(312,low),(540,mix(low,top,.33))])
        return
    if bg in URBAN:
        skyline(p,w,t,dx,bg,night,seed)
        if bg=='harbor': water(p,w,t,dx,seed,light,347)
        return
    sharp=bg in ('mountains','canyon','snow')
    for z in range(3):
        height=([216,175,89] if sharp else [121,110,59])[z]
        if bg=='sea': height*=.34
        c=mix(low,p.d,.32+z*.18)
        if bg=='snow': c=mix(p.l,p.b,.22+z*.19)
        if bg=='desert': c=mix(p.l,p.b,.42+z*.23)
        hill(p,-35,w+35,334+z*13,height,c,seed+z*13,dx*(.06+z*.12),sharp)
    if bg in ('forest','mountains','lake','river','snow','garden','bamboo','meadow'):
        for z in range(2):
            pitch=24+z*21
            for x,r in scatter(w,pitch,dx*(.26+.16*z),seed+z*18):
                size=r.uniform(47,139) if bg in ('forest','garden','bamboo') else r.uniform(13,66)
                c=mix(p.d,p.b,.52-z*.36)
                y=339+z*27+sin(x*.019+dx*.006)*9
                if bg=='bamboo':
                    c=mix(c,p.i,.26)
                    p.line(c,[(x,y),(x-30,0)],7+z*3)
                    for j in range(6):
                        yy=j*60+11
                        p.line(p.b,[(x-5-(y-yy)*.09,yy),(x+5-(y-yy)*.09,yy)],2)
                        p.poly(c,[(x-(y-yy)*.09,yy),(x+21,yy-19),(x+48,yy-15)])
                elif bg in ('garden','meadow'):
                    p.dot(c,x,y-size*.18,size*.57,size*.63)
                    p.box(p.d,x-2,y-size*.5,4,size*.7)
                else: fir(p,x,y,size,c)
    if bg in WATER:
        water(p,w,t,dx,seed,light)
        return
    ground=mix(p.b,p.d,.25)
    if bg=='snow': ground=p.l
    if bg in ('desert','canyon'): ground=mix(p.b,p.l,.28)
    if night: ground=mix(p.d,p.i,.12)
    stage.gradient([(369,ground),(435,mix(ground,p.d,.21)),(540,mix(ground,p.i,.56))])
    for x,r in scatter(w,32,dx,seed*3):
        y=r.uniform(375,507)
        p.poly(mix(ground,p.d,.44),[(x-12,y),(x,y-3),(x+29,y),(x-9,y+1)])
        if bg in ('forest','garden','meadow'):
            p.line(p.d,[(x-5,y),(x,y-14),(x+3,y),(x+9,y-18)],2)
            if r.random()<.48:
                p.dot(p.a if r.random()<.5 else p.l,x+9,y-18,4)


def atmosphere(stage,shot,t,dx,seed):
    p=Brush(stage)
    w=p.p.width
    bg=shot['world']
    weather=shot.get('weather') or stage.cfg['weather']
    if bg=='snow' and 'weather' not in shot: weather='snow'
    if bg in ('underwater','space','paper') and 'weather' not in shot: weather='clear'
    if bg in ('forest','garden','bamboo','meadow','snow'):
        for x,r in scatter(w,31,dx*1.4,seed*12):
            y=r.uniform(513,571)
            h=r.uniform(27,74)
            c=mix(p.i,p.d,r.uniform(0,.63))
            p.dot(c,x,y+18,44,28)
            for j in range(4):
                u=x+j*7
                s=18*cos(u*.15)+7*sin(u*.019+t*2)
                v=y-h*r.random()
                p.path(c,[(u-4,556),(u-6,521,u-12+s,v+15,u+s,v),(u+s+7,v+25,u+6,502,u+6,556)])
                if r.random()<.13 and bg!='snow':
                    p.dot(p.a if j%2 else p.l,u+s,v,3.7)
    if bg in ('street','city','harbor'):
        for x,r in scatter(w,519,dx*1.17,seed+19):
            p.box(p.i,x-87,519,720,23)
            p.box(p.i,x,492,13,48)
            p.line(p.d,[(x-68,511),(x+578,511)],3)
    if bg=='underwater' or weather=='bubbles':
        for x,r in scatter(w,18,dx*.38,seed+341):
            y=(r.random()*610-t*r.uniform(18,59))%610-24
            rad=r.uniform(2,13)
            px=x+sin(t*1.6+y*.026)*7
            p.arc(mix(p.b,p.l,.48),px,y,rad,rad,0,tau,1.1)
            p.dot(p.l,px-rad*.32,y-rad*.42,rad*.17)
    if weather=='clear' and bg in ('garden','meadow') and p.sid[0] in 'ABGIJ': weather='petals'
    if weather=='clear' and p.sid in ('J07','E03','C01','D09','G08','B05','J08'): weather='embers'
    if weather in ('rain','snow','petals','leaves','embers','fireflies'):
        rng=Random(831+seed)
        number={'rain':230,'snow':118,'petals':41,'leaves':31,'embers':57,'fireflies':40}[weather]
        for j in range(round(number*max(.55,w/960))):
            scale=rng.uniform(.31,1.4)
            speed={'rain':496,'snow':66,'petals':39,'leaves':51,'embers':-71,'fireflies':-11}[weather]
            wind={'rain':-105,'snow':31,'petals':48,'leaves':80,'embers':-24,'fireflies':2}[weather]
            y=(rng.random()*620+speed*t*scale)%620-40
            wave=sin(t*1.95+j)
            x=(rng.random()*(w+80)+(t*wind-dx*.39)*scale+(0 if weather=='rain' else wave*17))%(w+80)-40
            c=mix(p.l,p.b,max(0,.77-scale*.43))
            if weather=='rain':
                p.line(c,[(x,y),(x-4*scale,y+19*scale)],scale)
                if j%6==0:
                    b=(t*2.75+j*.34)%1
                    yy=rng.uniform(397,529)
                    p.arc(mix(p.l,p.d,.48+.5*b),x,yy,b*13,b*3,width=1)
            elif weather=='snow': p.dot(c,x,y,scale*2.4)
            elif weather in ('leaves','petals'):
                g=p.at(x,y,scale,angle=j+t*2)
                g.dot(p.a if j%3 else p.l,0,0,6,1+abs(wave)*2)
            else:
                p.dot(mix(p.a,p.l,.5+wave*.47),x,y,(1.5+.86*wave)*scale)
                if j%4==0: p.star(p.a,x,y,scale*(4+wave*2))
    if p.sid in ('B09','G09','I05','J09','G10','F06'):
        for x,r in scatter(w,89,dx*.44,seed+476):
            y=r.uniform(42,470)+13*sin(t*2+x)
            p.star(p.l,x,y,3+5*(1+cos(t*3+x)),4,.1,.18)
            if p.sid in ('J09','G10'):
                p.arc(p.l,x+10,y-10,14,14,0,tau,1.4)
    if p.sid in ('A08','B01','B02','B03','B04','D07','D10'):
        for j in range(3):
            y=20+10*j
            p.box(mix(p.i,p.b,.52),0,y,w,1)
        for y in (0,533): p.box(p.i,0,y,w,7)
