"""Check every decoded frame, including all 100 variants if supplied. No cloud credentials."""
from concurrent.futures import ThreadPoolExecutor
import argparse
from pathlib import Path
import subprocess
import json
import hashlib
import sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/animation-styles/scripts'))
from style import STYLES
from movie import probe


def check(file,vertical):
    streams=probe(file)['streams']
    assert len(streams)==1 and streams[0]['codec_type']=='video',file
    s=streams[0]
    assert s['codec_name']=='h264' and s['avg_frame_rate']=='24/1',file
    assert (s['width'],s['height'])==((216,384) if vertical else (512,288)),file
    assert abs(float(s['duration'])-(1.5 if vertical else 3))<.005,file
    expected=36 if vertical else 72
    cmd=['ffmpeg','-v','error','-xerror','-nostdin','-threads','1','-i',str(file),'-an','-vf','scale=96:54',
         '-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
    frames=np.frombuffer(subprocess.check_output(cmd),dtype=np.uint8).reshape(-1,54,96,3)
    assert len(frames)==int(s['nb_frames'])==expected,file
    stamp=hashlib.sha256(frames.tobytes()).hexdigest()
    diff=np.abs(np.diff(frames.astype(np.int16),axis=0))
    change=(diff.max(axis=-1)>12).sum(axis=(1,2))
    edited=int((change>10).sum())
    assert edited>=3 and float(frames.std())>4,(file,edited)
    return dict(seconds=float(s['duration']),frames=len(frames),changed=edited,signature=stamp)


def verify(pair):
    loc,alternate=pair
    return check(loc,False),check(alternate,True) if alternate else None


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dir',type=Path,default=ROOT/'docs/clips')
    p.add_argument('--alternate',type=Path)
    p.add_argument('--report',type=Path)
    args=p.parse_args()
    paths=[(args.dir/(s['id']+'.mp4'),args.alternate/(s['id']+'.mp4') if args.alternate else None) for s in STYLES]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results=dict(zip([s['id'] for s in STYLES],pool.map(verify,paths)))
    records=[r for seq in results.values() for r in seq if r]
    assert len({r['signature'] for r in records})==len(records)
    print('Verified',len(records),'distinct videos and',sum(r['frames'] for r in records),'decoded frames')
    print('Minimum transitions with visible movement',min(r['changed'] for r in records))
    if args.report:
        args.report.write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
