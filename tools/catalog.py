"""Build the 100-style bilingual GitHub catalog. Use --images to refresh small WebP previews."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
SKILL=ROOT/'skills/animation-styles'
sys.path.insert(0,str(SKILL/'scripts'))
from style import STYLES
from direction import shot
from studio import reference

GROUPS=dict(zip('ABCDEFGHIJ',('Everyday life','Retro fantasy','Action','Noir & mystery','Print & ink',
                             'Graphic design','Cartoons','Materials','Paper & paint','Light & color')))
PREVIEWS=DOCS/'assets/tiles'
LIVE='https://jasonlee16888.github.io/animation-styles/'
GALLERY='https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html'
CODE='`'


def tile(s,proof):
    return s['id']+('-proof' if proof else '')+'.webp'


def preview(args):
    s,proof=args
    # Reuse the exact tile boundaries used by the CLI, with a smaller file size for GitHub.
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'tile.png'
        reference(s,path,proof=proof)
        file=Path(folder)/'preview.webp'
        subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-i',str(path),
                        '-frames:v','1','-c:v','libwebp','-quality','86',str(file)],check=True)
        (PREVIEWS/tile(s,proof)).write_bytes(file.read_bytes())


def row(parts):
    return '| '+' | '.join(parts)+' |'


def name(s):
    return s['name']+' · '+s['title']


def index():
    lines=['# 100 种动画画风 · 100 animation styles','',
           '从缩略图进入每种画风的双语说明，查看同题原画、构图、动作、色板和提示词。画面里的角色和故事都可以替换。','',
           'Choose a thumbnail for a second illustration, framing notes, motion, palette, code direction and a ready-to-edit prompt. '
           'Every style works with your own subjects.','',
           f'[在线选画风 · Open gallery]({LIVE}) · [离线画廊 · Offline gallery]({GALLERY}) · [角色卡 · Characters](../skills/animation-styles/references/characters.md) · '
           '[模型 · APIs](../skills/animation-styles/references/providers.md) · [图稿授权 · Artwork](../ARTWORK.md)','',
           ' · '.join(f'[{group} {label}](styles/{group}.md)' for group,label in GROUPS.items())]
    for i,(g,label) in enumerate(GROUPS.items()):
        styles=STYLES[i*10:i*10+10]
        lines.extend(['',f"## [{g} · {styles[0]['group']} · {label}](styles/{g}.md)",''])
        for start in (0,5):
            part=styles[start:start+5]
            link=lambda s:f"styles/{g}.md#{s['id'].lower()}"
            lines.extend([row(f"[{s['id']}]({link(s)})" for s in part),row([':---:']*5),
                          row(f"[![{name(s)}](assets/tiles/{tile(s,False)})]({link(s)})" for s in part),
                          row(f"{s['name']}<br>{s['title']}" for s in part),''])
    return '\n'.join(lines).rstrip()+'\n'


def guide(g,rows):
    lines=[f"# {g} · {rows[0]['group']} · {GROUPS[g]}",'',
           f'[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery]({LIVE}) · [离线画廊 · Offline gallery]({GALLERY}) · '
           '[代码 · Code](../../skills/animation-styles/references/render.md) · '
           '[模型 · Video APIs](../../skills/animation-styles/references/providers.md)','',
           ' · '.join(f"[{s['id']}](#{s['id'].lower()})" for s in rows),'',
           '左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。','',
           'The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and '
           'shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.','',
           'Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).']
    for s in rows:
        key=s['id']
        palette='  '.join(CODE+color+CODE for color in s['palette'])
        pair=' '.join(f'<a href="../../skills/animation-styles/assets/{folder}/{g}.png">'
                      f'<img alt="{key} · {label}" src="../assets/tiles/{tile(s,proof)}" width="44%"/></a>'
                      for proof,folder,label in [(False,'art','Study'),(True,'proofs','Same story')])
        lines.extend(['','## '+key,'',f"**{name(s)}** · {s['render']['fps']} 姿势/秒 · poses per second · [用这款画风创作]({LIVE}#{key}) · [Direct a film]({LIVE}?lang=en#{key})",'',
                      pair,'',palette,'',
                      '| | 中文 | English |','|---|---|---|'])
        for label,zh,en in [('笔触 · Look','look','en_look'),('构图 · Framing','framing','framing_en'),
                            ('动作 · Motion','motion','motion_en'),('编程 · Code','code','code_en'),
                            ('避免 · Avoid','avoid','avoid_en')]:
            lines.append(row([label,s[zh],s[en]]))
        lines.extend(['','<details>','<summary>6 秒提示词 · Editable 6-second prompt</summary>',''])
        for lang,subject in [('zh','[替换为你的角色、地点和关键动作]'),('en','[Insert your character, setting and action]')]:
            spec=shot(s,subject,6,lang=lang)
            lines.extend([CODE*3+'text',spec['prompt'],CODE*3,''])
        lines.extend(['</details>','',CODE*3+'sh',f'python3 scripts/style.py show {key}',
                      f'python3 scripts/studio.py reference {key} --out {key}.png',
                      f'python3 scripts/studio.py reference {key} --proof --out {key}-proof.png',CODE*3])
    lines.extend(['','[全部画风 · Catalog](../catalog.md)',''])
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    action=parser.add_mutually_exclusive_group()
    action.add_argument('--images',action='store_true')
    action.add_argument('--check',action='store_true')
    args=parser.parse_args()
    jobs=[(s,p) for s in STYLES for p in [False,True]]
    if args.images:
        PREVIEWS.mkdir(parents=True,exist_ok=True)
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(preview,jobs))
    missing=[tile(s,p) for s,p in jobs if not (PREVIEWS/tile(s,p)).is_file()]
    if missing:
        sys.exit("Run tools/catalog.py --images to generate "+str(len(missing))+" missing previews")
    result={DOCS/'catalog.md':index()}
    for g in GROUPS:
        result[DOCS/'styles'/(g+'.md')]=guide(g,[s for s in STYLES if s['id'][0]==g])
    for path,body in result.items():
        if args.check:
            if not path.exists() or body!=path.read_text(encoding='utf-8'):
                sys.exit("Out of date: "+str(path))
        else:
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_text(body,encoding='utf-8')
    print('100 styles · 200 previews · 10 bilingual guides')


if __name__=='__main__':
    main()
