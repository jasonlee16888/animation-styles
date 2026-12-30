"""Affine vector brush used by the local motion engine. All geometry is in scene units."""
from math import cos, sin, pi, tau, hypot


def mix(a, b, t):
    return tuple(max(0, min(255, round(x + (y-x) * t))) for x, y in zip(a,b))


class Brush:
    def __init__(self, stage, x=0, y=0, sx=1, sy=None, angle=0, matrix=None):
        self.p = stage
        self.i, self.d, self.b, self.l, self.a = stage.ink, stage.dark, stage.base, stage.light, stage.accent
        sy = sx if sy is None else sy
        c, s = cos(angle), sin(angle)
        self.m = matrix or (sx*c, sx*s, -sy*s, sy*c, x, y)
        self.weight = max(.1, (hypot(*self.m[:2]) + hypot(*self.m[2:4])) / 2)
        self.flat = stage.mode in ("facets", "block")
        self.sid = stage.style['id']

    def xy(self, x, y):
        a, b, c, d, e, f = self.m
        return a*x+c*y+e, b*x+d*y+f

    def at(self, x, y, sx=1, sy=None, angle=0):
        sy = sx if sy is None else sy
        a, b, c, d = self.m[:4]
        u, v = cos(angle), sin(angle)
        mat = (sx*(a*u+c*v), sx*(b*u+d*v), sy*(c*u-a*v), sy*(d*u-b*v), *self.xy(x, y))
        return Brush(self.p, matrix=mat)

    def poly(self, color, points, edge=0):
        self.p.poly([self.xy(x, y) for x, y in points], color, edge*self.weight)

    def line(self, color, points, width=1):
        self.p.line([self.xy(x, y) for x, y in points], color, width*self.weight)

    def box(self, color, x, y, w, h, edge=0):
        self.poly(color, [(x,y), (x+w,y), (x+w,y+h), (x,y+h)], edge)

    def dot(self, color, x, y, rx, ry=None, edge=0):
        ry = rx if ry is None else ry
        if rx <= 0 or ry <= 0:
            return
        if edge or abs(self.m[1])+abs(self.m[2]) > 1e-6:
            n = 8 if self.p.mode == 'facets' else (12 if self.flat else max(14, min(52, int(max(rx, ry)*self.weight))))
            self.poly(color, [(x+rx*cos(tau*j/n), y+ry*sin(tau*j/n)) for j in range(n)], edge)
        else:
            self.p.oval(*self.xy(x,y), abs(rx*self.m[0]), abs(ry*self.m[3]), color)

    def path(self, color, points, edge=0, stroke=0):
        p = [tuple(c for j in range(0,len(row),2) for c in self.xy(row[j],row[j+1])) for row in points]
        if self.flat:
            simplified = [p[0]]
            for seg in p[1:]:
                if len(seg)==6:
                    x,y = simplified[-1]
                    a,b,c,d,e,f = seg
                    simplified.append(((x+3*a+3*c+e)/8, (y+3*b+3*d+f)/8))
                simplified.append(seg[-2:])
            p = simplified
        self.p.path(color, p, edge*self.weight, stroke*self.weight)

    def arc(self, color, x, y, rx, ry, first=0, last=tau, width=1):
        n = 10 if self.flat else 32
        self.line(color, [(x+rx*cos(first+(last-first)*k/n),y+ry*sin(first+(last-first)*k/n))
                          for k in range(n+1)], width)

    def star(self, color, x, y, size, count=4, angle=0, inner=.28):
        points = []
        for j in range(count*2):
            a, r = angle+j*pi/count, size*(inner if j%2 else 1)
            points.append((x+cos(a)*r,y+sin(a)*r))
        self.poly(color,points)
