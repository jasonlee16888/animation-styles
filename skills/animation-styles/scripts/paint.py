"""Small vector stage with a palette-aware ink and paper pass. Coordinates are logical pixels."""
from math import pi, sin, cos, tau
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageColor, ImageFilter, ImageOps


def mix(a, b, t):
    return tuple(max(0, min(255, round(x + (y-x) * t))) for x, y in zip(a,b))


@lru_cache(maxsize=8)
def texture(w,h,finish,seed):
    rng = np.random.default_rng(seed)
    y,x = np.ogrid[:h,:w]
    v = max(w,h)/960
    n = rng.standard_normal((h,w),dtype=np.float32)
    if finish=="print":
        f = np.sin((x+y*.74)*1.6/v)
        return (n*8 - 44*(f>.78) - 20*(np.cos((x-y*.71)*1.35/v)>.87)).astype('int16')
    if finish=="dots":
        f = np.cos((x+y)*.73/v)+np.cos((x-y)*.73/v)
        return (n*1.5-61*(f>1)).astype('int16')
    if finish=="chalk":
        m = np.roll(n,1,1)+np.roll(n,(-1,2),(0,1))+np.roll(n,(-2,3),(0,1))
        return (n*12+m*6).astype('int16')
    amount = {'cel':1.6,'film':5,'paper':6,'grain':10,'glow':3}.get(finish,0)
    return (n*amount).astype('int16')


class Stage:
    def __init__(self,style,width=960,height=540,logical=(960,540)):
        self.style=style
        self.cfg=style['render']
        self.ink,self.dark,self.base,self.light,self.accent=[ImageColor.getrgb(s) for s in style["palette"]]
        self.mode=self.cfg['finish']
        self.w,self.h=width,height
        self.width,self.height=logical
        if abs(width/height-logical[0]/logical[1])>.001:
            raise ValueError("逻辑画布与导出比例需要一致。")
        self.scale=(min(1.0,320/max(logical)) if self.mode=="pixel"
                    else max(width, height, min(1440, max(840, max(width,height)*1.5)))/max(logical))
        self.size=tuple(round(dim*self.scale) for dim in logical)
        self.im=Image.new('RGB',self.size,self.light)
        self.draw=ImageDraw.Draw(self.im)

    def gradient(self, stops):
        d=self.draw
        w,h=self.size
        for (a,c1),(b,c2) in zip(stops,stops[1:]):
            start,end=round(a*self.scale),round(b*self.scale)
            for j in range(start,end+1):
                t=(j-start)/max(1,end-start)
                if self.mode in ['block','facets','paper']: t=round(t*3)/3
                d.line((0,j,w,j),fill=mix(c1,c2,t))

    def coords(self,pts):
        s=self.scale
        return [(round(x*s),round(y*s)) for x,y in pts]

    def poly(self,pts,color,edge=0):
        p=self.coords(pts)
        self.draw.polygon(p,fill=color)
        if edge and self.cfg['stroke']:
            self.draw.line(p+[p[0]],fill=self.ink,width=max(1,round(edge*self.cfg['stroke']*self.scale)),joint="curve")

    def line(self,pts,color,thickness=1):
        self.draw.line(self.coords(pts),fill=color,width=max(1,round(thickness*self.scale)),joint='curve')

    def oval(self,x,y,rx,ry,color):
        if self.mode=='facets':
            self.poly([(x+rx*cos(i*tau/8),y+ry*sin(i*tau/8)) for i in range(8)],color)
        else:
            self.draw.ellipse(self.coords([(x-rx,y-ry),(x+rx,y+ry)]),fill=color)

    def path(self,color,pts,edge=0,stroke=0):
        # Two numbers for a line, six for a cubic segment.
        out=[pts[0]]
        count=3 if self.mode=='facets' else 14
        for seg in pts[1:]:
            if len(seg)==2:
                out.append(seg)
                continue
            x,y=out[-1]
            a,b,c,d,e,f=seg
            for i in range(1,count+1):
                t=i/count
                u=1-t
                out.append((x*u**3+3*t*u*u*a+3*t*t*u*c+e*t**3,y*u**3+3*t*u*u*b+3*t*t*u*d+f*t**3))
        if stroke: self.line(out,color,stroke)
        else: self.poly(out,color,edge)

    def finish(self):
        mode=self.mode
        aa=Image.Resampling
        if mode=="pixel":
            # A fixed palette avoids per-frame color flicker. Keep one-pixel lines sharp.
            if self.im.getcolors(16) is not None:
                return self.im.resize((self.w,self.h),aa.NEAREST)
            colors=[self.ink,self.dark,self.base,self.light,self.accent]
            for a,b in [(0,1),(1,2),(2,3),(0,4),(3,4)]:
                colors.extend(mix(colors[a],colors[b],f) for f in (.34,.67))
            colors.append(mix(self.light,(255,255,255),.7))
            pal=Image.new("P",(1,1))
            pal.putpalette([c for rgb in colors*16 for c in rgb])
            pixels=self.im.quantize(palette=pal,dither=Image.Dither.NONE)
            return pixels.convert('RGB').resize((self.w,self.h),aa.NEAREST)
        im=self.im.resize((self.w,self.h),aa.LANCZOS)
        sid=self.style["id"]
        if sid=='F10':
            edges=im.convert("L").filter(ImageFilter.FIND_EDGES).point(lambda v:min(255, v*3))
            return ImageOps.colorize(edges,self.ink,self.accent)
        if sid=='F08':
            return ImageOps.colorize(im.convert("L").point(lambda v:255 if v>120 else 0),self.ink,self.base)
        if sid=='D03':
            return ImageOps.colorize(im.convert("L").point(lambda v:0 if v<52 else min(255,v*2)),self.ink,self.light)
        if sid=='E10':
            im=ImageOps.colorize(im.convert('L'),self.ink,self.light,mid=self.base)
        if mode=='glow':
            blur=im.filter(ImageFilter.GaussianBlur(self.w/78))
            im=Image.composite(blur,im,blur.convert('L').point(lambda v: min(108,max(0,v-80))))
        if mode in ['ink','pixel','block','facets']: return im
        if self.style["id"]=="I07": im=im.filter(ImageFilter.GaussianBlur(self.w/630))
        arr=np.asarray(im,dtype='int16')
        if mode=='paper':
            # Relief follows each edge rather than a static overlay.
            lum=np.asarray(im.convert('L'),dtype='int16')
            d=max(1,self.w//420)
            ridge=lum-np.roll(lum,(d,d),(0,1))
            arr+=np.clip(ridge//2,-44,31)[:,:,None]
        n=texture(self.w,self.h,mode,int(self.style['id'],36))
        if mode in ('print','dots'):
            n=np.where(arr.mean(axis=2)<182,n,n//5)
        arr+=n[:,:,None]
        return Image.fromarray(arr.clip(0,255).astype('uint8'))
