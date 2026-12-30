"""Original shot for comparing art direction. Acts as an example scene for render.py."""
from math import sin, cos, tau, pi
from random import Random
from paint import mix

LOGICAL=(960,540)


def draw(p,t):
    ink,dark,base,light,accent=p.ink,p.dark,p.base,p.light,p.accent
    sid=p.style['id']
    night=p.cfg['light']=='night'
    mist=p.cfg['light']=='mist'
    sunset=p.cfg['light']=='sunset'
    simple=p.mode in ['block','paper','facets']
    white=mix(light,(255,255,248),.67)
    sun=mix(light,white,.58)
    sky=ink if night else (mix(base,light,.66) if mist else base)
    if sid in ['A02','A03','A04','B06']:sky=accent
    if sid=='I09':sky=white
    horizon=mix(dark,base,.62) if night else mix(light,white,.48 if not sunset else .13)
    if sid in ['I09','F08','F10']: horizon=sky
    sea=mix(dark,sky,.63) if not sunset else mix(base,dark,.31)
    p.gradient([(0,sky),(293,horizon),(294,mix(horizon,sea,.26)),(540,sea)])
    rng=Random(408)
    x0,y0=687,144 if night else 179
    if night:
        for k in range(95):
            x,y=rng.random()*960,rng.random()*245
            r=rng.uniform(.35,1.65)*(.8+.19*sin(t*2+k))
            p.oval(x,y,r,r,mix(sky,light,rng.uniform(.3,.9)))
            if k%18==0:
                p.line([(x-4,y),(x+4,y)],light,.55)
                p.line([(x,y-5),(x,y+5)],light,.6)
    if sid=='J10':
        for j in range(90):
            x=j*10+10
            y=68+sin(j*.12+t)*37+cos(j*.17)*12
            p.line([(x,y+25),(x+66,y-125)],mix(sky,accent,.25+.17*cos(j*.16+t)),12)
    if sid=='H01':sun=accent
    radius=61 if not simple else 78
    if not simple and not mist:
        for i in range(24,0,-1):
            r=radius+i*1.75
            p.oval(x0,y0,r,r,mix(mix(sky,horizon,y0/293),light,.22-i*.0085))
    p.oval(x0,y0,radius,radius,sun)
    if sid in ['C09','F08']:p.oval(x0,y0,radius,radius,accent)
    # High cumulus lit along the upper edge, sliding at two different depths.
    for j,(cx,cy,sz) in enumerate([(100,86,1.1),(1010,126,1.1),(803,201,.55),(472,144,.4),(180,218,.68)]):
        x=cx-4*t*(1+j*.11)
        c=mix(sky,horizon,cy/293)
        face=mix(c,sun,.82 if not night else .09)
        shade=mix(c,dark,.15 if not night else .33)
        for layer in range(2):
            col=face if layer==0 else shade
            for k in range(20 if not simple else 10):
                a=rng.uniform(-145,145)*sz
                radius=sz*rng.uniform(10,45)*(1-abs(a)/(177*sz))+.6
                y=cy-(1-layer)*radius*.82
                if simple:
                    p.poly([(x+a-radius*3,y+4),(x+a,y-radius),(x+a+radius*2,y+4)],col)
                else:
                    p.oval(x+a,y,radius*1.8,radius*.95,col)
            p.line([(x-171*sz,cy+9*sz),(x+165*sz,cy+9*sz)],col,sz*3)
            p.line([(x-206*sz,cy+15*sz),(x+64*sz,cy+15*sz)],col,1.2)
    for layer in range(3):
        ridge=mix(horizon,dark,.18+layer*.16)
        pts=[]
        for x in range(-10,980,6 if not simple else 32):
            h=18+18*cos(x*.009+layer*1.89)+sin(x*.027-layer*1.6)*6+5*sin(x*.062)
            h+=44*max(0,(x-740)/210)+36*max(0,(440-x)/350)
            pts.append((x,275+layer*13-h*.82+rng.uniform(-3,3)))
        p.poly(pts+[(980,294+layer*5),(-10,294+layer*5)],ridge)
    # Houses, roofs and a hilltop lighthouse.
    for j in range(43):
        x=rng.uniform(763,967)
        y=284-(x-763)*.21+rng.uniform(-14,17)
        w=rng.uniform(8,24)
        h=rng.uniform(6,19)
        p.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],mix(dark,horizon,rng.random()*.6))
        p.poly([(x,y),(x+w*.32,y-5),(x+w+2,y)],dark)
        p.line([(x+3,y+3),(x+6,y+3)],light,1.6)
    p.poly([(861,239),(866,173),(878,173),(884,239)],mix(light,dark,.16),1)
    p.poly([(873,174),(878,174),(884,239),(875,239)],mix(base,dark,.23))
    p.poly([(862,215),(863,203),(881,203),(882,215)],accent)
    p.poly([(864,190),(865,183),(879,183),(879,190)],accent)
    p.poly([(860,177),(860,173),(865,173),(865,160),(878,160),(878,173),(883,173),(883,177)],ink)
    p.poly([(862,160),(872,152),(881,160)],ink)
    p.line([(872,145),(872,155)],ink,1)
    p.oval(871.5,166,4,4,sun)
    p.poly([(791,263),(842,245),(862,234),(898,229),(962,202),(970,283),(789,288)],mix(dark,base,.18))
    for j in range(250 if not simple else 48):
        y=rng.uniform(306,540)
        x=rng.random()*990+sin(t*2+j)*10
        w=rng.uniform(3,29)*(y-200)/195
        c=mix(sea,horizon,.18+rng.random()*.54)
        if abs(x-x0)<(y-270)*.37:
            c=mix(sea,light,.5+.42*sin(3*t+j))
        p.poly([(x-w,y),(x+w*.21,y-rng.uniform(.5,2.2)),(x+w,y),(x,y+1)],c)
    bridge(p,t,night)
    for j in range(6):
        x=(1060-88*j-59*t)%1150-50
        y=72+39*sin(1.7*j)+j*13+8*sin(t*1.2+j)
        span=11+j*1.4
        wing=(sin(t*4+j)*.51+.25)*span
        c=light if night else ink
        p.path(c,[(x-span,y-wing),(x-9,y-wing-4,x-4,y-6,x,y),
                  (x+4,y-8,x+9,y-wing-2,x+span,y-wing+1),
                  (x+5,y-3,x+4,y-1,x,y+2),(x-5,y-3,x-7,y-3,x-span,y-wing)])
    portrait(p,t,night)
    # Foreground sedges bend at their roots and respond to the wind with a phase delay.
    for j in range(82):
        x=rng.uniform(552,1010)
        z=(x-542)*.27
        y=538-rng.uniform(-33,z)
        end=x-rng.uniform(4,62)+13*sin(t*2.7+x*.035)
        col=ink if j%4 else dark
        p.path(col,[(x,558),(x-3,526,end+14,y+10,end,y),(end+15,y+6,x+4,522,x+8,558)])
        if j%4==0:
            p.line([(end+8,y+10),(end-13,y-15)],accent,2)
            for k in range(6):
                p.oval(end+5-3*k,y+7-4*k,4-k*.35,2,mix(accent,light,.2+k*.07))
    weather=p.cfg['weather']
    count=160 if weather!='clear' else 15
    for k in range(count):
        speed=rng.uniform(.4,1.6)
        x=(rng.random()*1160-t*speed*83)%1160-100
        y=(rng.random()*630+t*speed*({'rain':330,'snow':69}.get(weather,15)))%630-45
        if weather=='rain':p.line([(x,y),(x-4,y+14*speed)],mix(light,base,.47),.7)
        if weather=='snow':p.oval(x+9*sin(t*1.7+k),y,speed*2,speed*2,white)
        if weather=='clear':
            dy=sin(k+5*t)*4
            p.poly([(x,y),(x+3,y-2),(x+10,y+dy),(x+4,y+1)],light if k%3 else accent)


def bridge(p,t,night):
    ink,dark,base,light,accent=p.ink,p.dark,p.base,p.light,p.accent
    def rail(x):return 378-(x-300)*.058
    def rect(x,y,w,h,c):
        p.poly([(x,rail(x)+y),(x+w,rail(x+w)+y),(x+w,rail(x+w)+y+h),(x,rail(x)+y+h)],c)
    for x in range(-31,1020,144):
        y=rail(x)
        p.poly([(x-6,y),(x+19,y-2),(x+31,y+86),(x-12,y+89)],ink)
        p.poly([(x-6,y),(x+2,y),(x-1,y+84),(x-12,y+89)],dark)
        rect(x-18,80,54,9,dark)
        rect(x-20,91,62,2,light)
        p.line([(x+9,y+46),(x+64,y+7),(x+96,y+5),(x+146,y+37)],ink,7)
        for k in range(4):
            a=x+36*k
            p.line([(a,y+6),(a+17,y+19),(a+36,y+4)],ink,3)
    rect(-5,0,1000,12,ink)
    rect(-5,2,1000,3,mix(base,dark,.5))
    rect(-5,-2,1000,1.8,light)
    trainx=981-147*(t%10)
    for i in range(4):
        x=trainx+i*118
        rect(x,-37,114,32,light if not night else mix(base,light,.27))
        rect(x,-40,114,4,dark)
        rect(x+24,-44,57,4,dark)
        rect(x,-14,114,8,accent)
        rect(x,-6,118,4,ink)
        rect(x,-35,114,2,accent)
        for k in range(7):
            rect(x+k*15+6,-31,11,12,dark if not night else light)
            rect(x+k*15+8,-31,2,10,mix(base,light,.54))
        if not i:
            rect(x,-31,10,14,ink)
            rect(x,-11,6,4,light)
    for x in range(221,1010,181):
        y=rail(x)
        p.line([(x+5,y),(x,y-89)],ink,3)
        p.line([(x-15,y-78),(x+24,y-80)],dark,3)
        p.line([(x,y-65),(x+18,y-79)],ink,1.7)
        p.path(ink,[(x,y-82),(x+78,y-74,x+142,y-80,x+196,y-93)],stroke=1.1)
        p.path(ink,[(x,y-64),(x+63,y-59,x+120,y-63,x+196,y-75)],stroke=1)


def portrait(p,t,night):
    ink,dark,base,light,accent=p.ink,p.dark,p.base,p.light,p.accent
    hair=mix(ink,dark,.28)
    shine=mix(hair,base,.46)
    skin=mix(light,(255,206,157),.45)
    if night: skin=mix(skin,base,.38)
    shade=mix(skin,dark,.46)
    jacket=mix(dark,base,.32)
    rim=mix(light,accent,.2)
    draw=p.path
    gust=sin(t*3.8)+.42*sin(t*6.4)
    # Body, shoulders, diagonal satchel strap.
    draw(jacket,[(91,550),(107,486,125,391,178,374),(266,329),(348,361),
                (393,399,387,486,450,550)],1.8)
    draw(ink,[(98,550),(118,447,113,407,170,376),(239,367),
                (145,426,197,428,141,521),(217,489),(186,550)])
    draw(dark,[(345,413),(371,428,367,482,393,542),(215,542),
                 (271,510),(253,518),(183,535),(249,469,277,424,345,413)],1.6)
    draw(jacket,[(371,452),(332,469,312,502,255,519),(324,505),(279,541),(395,541)])
    draw(mix(jacket,light,.38),[(335,397),(378,406,365,454,392,491),(366,464),(356,429),(344,416)])
    draw(ink,[(196,375),(239,392),(212,447,198,490,194,550),(148,550),
              (146,479,173,421,196,375)])
    draw(mix(dark,accent,.19),[(206,383),(229,394),(199,448,187,511,184,543),
                            (155,543),(160,483,177,424,206,383)])
    p.poly([(162,477),(202,486),(197,511),(158,502)],rim,1)
    p.poly([(166,482),(197,489),(194,505),(163,499)],dark)
    # Rear silhouette, neck, face and small rim of reflected sky.
    draw(hair,[(293,115),(225,69,126,145,146,220),(135,257,96,268+7*gust,85,247+8*gust),
               (101,309,179,316,222,295),(190,323),(314,291)],1)
    draw(shade,[(217,225),(315,272),(321,361),(256,395),(200,341),(227,290,228,272,217,225)],1.1)
    draw(ink,[(222,280),(291,287),(314,312),(316,347),(248,310),(220,308)])
    face=[(267,107),(320,96,363,138,368,181),(367,204),(362,215,375,220,389,233),
          (390,236,382,238,376,239),(374,248),(369,251),(374,255),(369,263),
          (367,281,365,290,356,290),(300,283),(255,253),(225,201)]
    draw(skin,face,1.65)
    draw(shade,[(274,134),(344,130),(361,178),(351,172),(322,150),(300,204),(294,232),
                (260,242),(305,281),(279,274),(219,229),(220,155)])
    draw(mix(shade,skin,.45),[(342,230),(304,233),(316,250),(342,243)])
    draw(rim,[(363,208),(370,221),(389,233),(380,234),(367,222)])
    p.line([(371,252),(360,253),(354,251)],ink,1)
    p.line([(366,264),(360,264)],shade,1)
    for i in range(4):p.line([(317+i*5,235),(313+i*5,240)],shade,1)
    draw(ink,[(312,184),(324,178,343,176,352,182),(338,180,323,185,312,184)])
    # The eye closes independently from the hair in the wind.
    if (t+.37)%3.6<.14:
        draw(ink,[(320,200),(328,208,345,205,348,199)],stroke=2)
    else:
        draw((255,247,222),[(317,202),(321,195,338,192,347,198),(346,210,339,214,321,208)])
        p.oval(338,203,6.6,8.7,ink)
        p.oval(338,207,4.3,3.7,dark)
        p.oval(341,200,1.9,1.9,light)
        draw(ink,[(310,194),(323,198),(333,191,344,193,352,199),
                  (336,196,331,198,319,203)])
        draw(ink,[(332,214),(339,214,343,212,345,211)],stroke=1.1)
    # Hair crown and layered swept strands. Free ends lag progressively.
    draw(hair,[(329,136),(318,169,287,183,279,224),
               (275,241,287,254,296,259),(270,254,257,238,251,216),
               (235,258,198,278,148,265),(185,251),(122,266,106,242,77,223+8*gust),
               (119,238,142,212,157,164),(183,88,226,83,271,91),
               (305,78,350,99,366,137),(383,165,377,189,387,194),
               (366,186,357,166,355,151),(352,166,359,175,362,181),
               (338,164,333,153,329,136)],1.45)
    draw(shine,[(155,184),(184,92,247,98,273,104),(230,106,214,131,185,165),
               (219,142),(184,186,177,208,125,224+6*gust)])
    draw(shine,[(244,163),(247,144,281,109,305,116),(283,126),(295,124),
               (277,138,259,145,244,163)])
    draw(shine,[(303,99),(331,98,364,124,365,149),(346,131),(347,140)])
    draw(dark,[(163,164),(180,112,209,84,260,95),(204,99,191,132,163,164)])
    draw(rim,[(259,94),(306,74,357,107,364,135),(344,114,312,92,259,94)])
    draw(shade,[(241,221),(219,199,215,242,242,252),(257,255),(255,236)],1.4)
    draw(dark,[(231,233),(231,214,248,230,245,243),(240,235),(238,238)])
    p.oval(247,250,4,4,light)
    for i in range(6):
        y=183+16*i
        dx=43*cos(i*4)
        v=15*sin(3.5*t+i*.7)
        draw(hair,[(216,y-46),(140,y-16,109+dx,y+53+v,29+dx,y-9+v),
                   (97+dx,y+37+v,145,y-36,216,y-56)])
    draw(hair,[(299,109),(279,61,228,95+gust*12,211,67+gust*18),
               (238,94+gust*11,282,55,302,109)])
    # Scarf. Encode an outward travelling wave along the free length of cloth.
    shadow=mix(ink,accent,.49)
    for i in range(2):
        top=[]; bottom=[]
        for k in range(87):
            u=k/86
            x=239-295*u
            y=330+u*(71*i-55)+u*29*sin(6.8*u-3*t+i)+9*sin(4.1*u-2*t)
            w=(37+12*cos(6*u-2.6*t))*(1-.38*i)
            top.append((x,y))
            bottom.append((x,y+w))
        p.poly(top+bottom[::-1],accent if i==0 else shadow,1.4)
        p.line(top,rim if i==0 else accent,2.5)
    draw(accent,[(186,302),(236,290,302,315,342,338),(359,351,343,365,347,388),
                (313,396,239,374,174,352),(161,335,164,312,186,302)],1.5)
    draw(shadow,[(167,328),(208,355,302,377,331,378),(277,370,246,353,221,341),
                 (301,369,340,371,347,362),(347,388),(280,406,227,361,173,353)])
    draw(rim,[(208,304),(244,301,333,330,343,342),(305,332,258,313,208,304)])
