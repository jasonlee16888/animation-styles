#!/usr/bin/env python3
"""Produce the gallery's 108 offline voice auditions. No cloud service or key."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]/'skills'/'animation-styles'
sys.path.insert(0,str(ROOT/'scripts'))
from voices import ROUTES, profile

SENTENCES={'zh':'小满，咱们一起去看星星吧。','ja':'ルナ、一緒に星を見に行こう。',
           'en':"Luna, let's go see the stars together."}


def speakers():
    for name in [str(i) for i in range(103)]+ROUTES['kokoro-ja'].presets.split('|'):
        v=profile(dict(provider='kokoro' if name.isdigit() else 'kokoro-ja',voice=name))
        yield v,SENTENCES[v['language'][:2]]


def build(folder,source):
    from speech_io import take
    from soundtrack import _decode, _level, _edge_trim
    folder.mkdir(parents=True,exist_ok=True)
    for v,text in speakers():
        name=v['voice']
        raw=(source/(name+'.wav')).read_bytes() if source else take(v,text)
        y=_level(_edge_trim(_decode(raw)),0)
        if not .5<len(y)/48000<12: raise ValueError('Check speaker '+name)
        out=folder/(name+'.mp3')
        subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-f','f32le','-ar','48000','-ac','1',
                        '-i','pipe:0','-map_metadata','-1','-ar','24000','-b:a','80k',str(out)],
                       input=y.astype('<f4').tobytes(),check=True)
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=ROOT/'assets/voices')
    parser.add_argument('--source',type=Path,help='Reuse previously generated WAVs by ID')
    args=parser.parse_args()
    build(args.out,args.source)
