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
from direction import DETAILS, lock
from providers import ROUTES
from writer import WRITERS
from voices import ROUTES as SPEECH
from voice_samples import speakers


def make_gallery(prefix='', portable=False):
    pictures = {}
    for part in ('art', 'proofs'):
        for group in 'ABCDEFGHIJ':
            file = part + '/' + group + '.png'
            if portable:
                pictures[part + group] = 'data:image/png;base64,' + base64.b64encode((ASSETS/file).read_bytes()).decode('ascii')
            else:
                pictures[part + group] = prefix + file
    reel='films/yesterdays-post'
    def media(ext,mime,stem=reel):
        if not portable:
            return prefix+stem+ext
        raw=(ASSETS/(stem+ext)).read_bytes()
        return 'data:'+mime+';base64,'+base64.b64encode(raw).decode('ascii')
    trailer=dict(poster=media('.jpg','image/jpeg'),movie=media('.mp4','video/mp4'),
                 en=json.loads((ASSETS/(reel+'.en.json')).read_text(encoding='utf-8')))
    config = dict(
        trailer=trailer,
        speech={k:r.public() for k,r in SPEECH.items()},
        auditions=[dict(voice=v['voice'],provider=v['provider'],language=v['language'],text=t,
                        src=media('.mp3','audio/mpeg','voices/'+v['voice'])) for v,t in speakers()],
        dubbing={k:dict(movie=media('.mp4','video/mp4','films/voices-'+k),
                    plan=json.loads((ASSETS.parent/'examples/luna'/f'dialogue.{k}.json').read_text(encoding='utf-8')))
                 for k in ('zh','ja','en','story')},
        luna={k:dict(poster=media('.jpg','image/jpeg','films/luna-'+k),
                     movie=media('.mp4','video/mp4','films/luna-'+k)) for k in ('H01','B03','H08')},
        lunaPlan={lang:json.loads((ASSETS.parent/'examples/luna'/f'film.{lang}.json').read_text(encoding='utf-8'))
                  for lang in ('zh','en')},
        sample={lang:json.loads((ROOT/'examples/lilac-orbit'/f"film.{lang}.json").read_text(encoding='utf-8'))
                for lang in ('zh','en')},
        styles=[dict(s, lock=lock(s), lock_en=lock(s,'en')) for s in STYLES],
        images=pictures, physics=DETAILS,
        video={k:r.public() for k,r in ROUTES.items()},
        writers=list(WRITERS),
    )
    text = json.dumps(config, separators=(',',':'), ensure_ascii=False).replace('</', r'<\/')
    template = (ROOT/'tools/gallery.html').read_text(encoding='utf-8')
    for ext in ('html','css','js'):
        template=template.replace('/*VOICES.'+ext+'*/',(ROOT/'tools'/('voices.'+ext)).read_text(encoding='utf-8'))
    # Only the repository site ships docs/assets/tiles. Both offline editions are independent.
    before, rest = template.split('// BEGIN WEB\n')
    preview, after = rest.split('// END WEB\n')
    template = before + (preview if prefix and not portable else '') + after
    return template.replace('/*DATA*/{}', text)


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
