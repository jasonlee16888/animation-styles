"""Check internal documentation links and localized entrances without web access."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
LANGS=('zh-CN','zh-TW','ja','ko','fr','pt-BR','es','tr','id','de')


def main():
    readmes={ROOT/'README.md',*(ROOT/f'docs/i18n/README.{id}.md' for id in LANGS)}
    docs=set(readmes)
    for folder in ('skills/animation-styles','docs','examples'):
        docs.update((ROOT/folder).rglob('*.md'))
    docs.add(ROOT/'ARTWORK.md')
    links=0
    errors=[]
    for src in sorted(docs):
        text=src.read_text(encoding='utf-8')
        urls=re.findall(r'\]\(([^()\s]+)\)|(?:src|href)="([^"]+)"',text)
        targets=set()
        for a,b in urls:
            url=urlsplit(a or b)
            if url.scheme=='https':
                continue
            if url.scheme or url.netloc:
                errors.append((src.name,a or b))
                continue
            dest=(src.parent/unquote(url.path)).resolve() if url.path else src
            targets.add(dest)
            links+=1
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append((str(src.relative_to(ROOT)),a or b))
                continue
            if url.fragment and dest.suffix=='.md':
                titles=re.findall(r'^#+\s+(.+)$',dest.read_text(encoding='utf-8'),re.M)
                slugs=[re.sub(r'[^\w -]','',t.lower()).replace(' ','-') for t in titles]
                if unquote(url.fragment) not in slugs:
                    errors.append((str(src.relative_to(ROOT)),a or b))
        if src in readmes:
            if readmes-{src}-targets:
                errors.append((src.name,'missing language link'))
            if 'npx skills add jasonlee16888/animation-styles --skill animation-styles' not in text:
                errors.append((src.name,'missing install command'))
    if errors:
        for file,link in errors:
            print(file,link,file=sys.stderr)
        sys.exit('Fix the links above')
    print(f'{len(readmes)} languages · {len(docs)} documents · {links} internal links verified')


if __name__=='__main__':
    main()
