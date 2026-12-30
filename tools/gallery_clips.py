"""Generate the 100 local reference clips from bilingual example briefs."""
import argparse
import json
import os
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/animation-styles/scripts'))
from style import STYLES
from story import plan
from movie import encode, probe


def render(spec):
    style,path,variant=spec
    target=Path(path)/(style['id']+'.mp4')
    if not target.exists():
        demo=style['demo'] if not variant else ('A fox jumps in a forest' if '狐狸' not in style['demo'] else 'A rocket flies through space')
        movie=plan(demo,style['id'],3 if not variant else 1.5,'16:9' if not variant else '9:16')
        encode(movie,target,512 if not variant else 216,24,20)
    result=probe(target)
    return target.name,result['streams'][0]['nb_frames'],target.stat().st_size


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir',type=Path,default=ROOT/'docs/clips')
    parser.add_argument('--variant',action='store_true')
    parser.add_argument('--jobs',type=int,default=3)
    parser.add_argument('--ids',nargs='+')
    args=parser.parse_args()
    if args.variant and args.dir==ROOT/'docs/clips': parser.error('Use a separate --dir for variant testing')
    args.dir.mkdir(parents=True,exist_ok=True)
    rows=[(s,args.dir,args.variant) for s in STYLES if not args.ids or s['id'] in args.ids]
    with ProcessPoolExecutor(max_workers=args.jobs) as executor:
        for name,n,size in executor.map(render,rows):
            print(name, n, size,flush=True)
