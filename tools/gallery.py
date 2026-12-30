#!/usr/bin/env python3
"""Build the gallery. --portable also produces a movable offline copy with all 200 illustrations."""
import argparse
import base64
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'skills/animation-styles/assets'
sys.path.insert(0, str(ASSETS.parent / 'scripts'))
from style import STYLES
from direction import DETAILS, lock, beat_sheet
from providers import ROUTES
from writer import WRITERS


def make_gallery(prefix='', portable=False):
    pictures = {}
    for part in ('art', 'proofs'):
        for group in 'ABCDEFGHIJ':
            file = part + '/' + group + '.png'
            if portable:
                pictures[part + group] = 'data:image/png;base64,' + base64.b64encode((ASSETS/file).read_bytes()).decode('ascii')
            else:
                pictures[part + group] = prefix + file
    config = dict(
        styles=[dict(s, lock=lock(s), lock_en=lock(s,'en')) for s in STYLES],
        images=pictures, physics=DETAILS,
        video={k:r.public() for k,r in ROUTES.items()},
        writers=list(WRITERS),
    )
    text = json.dumps(config, separators=(',',':'), ensure_ascii=False).replace('</', r'<\/')
    return (ROOT/'tools/gallery.html').read_text(encoding='utf-8').replace('/*DATA*/{}', text)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--portable',type=Path,help='Optional output path for the self-contained .html')
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    paths = [(ROOT/'index.html','skills/animation-styles/assets/',False),(ASSETS/'gallery.html','',False)]
    if args.portable:
        if args.portable.suffix.lower() != '.html' or args.portable.resolve() in [p for p,_,_ in paths]:
            parser.error('Use a separate .html file')
        paths.append((args.portable,'',True))
    for path,prefix,portable in paths:
        new = make_gallery(prefix,portable)
        if args.check:
            if new != path.read_text(encoding='utf-8'):
                sys.exit(f'Stale gallery: {path}')
        else:
            path.write_text(new,encoding='utf-8')
            print(path)
