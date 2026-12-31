"""Create release assets from tracked skill files and the optional local B03 production art."""
import argparse
from pathlib import Path
import subprocess
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED,ZIP_STORED

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/animation-styles'
SHOTS=ROOT/'examples/lilac-orbit'
CELS=('battery batterybay beacon boy cabin catch charge courier fall jump liner pen pilot reading rear '
      'resolve room scooter skylight spring station storm town tumble writing').split()


def bundle(out,sources):
    with ZipFile(out,'x') as dest:
        for source,name in sources:
            if source.is_symlink() or not source.is_file():raise ValueError(source.name)
            entry=ZipInfo(name)
            entry.external_attr=(0o100644 << 16)
            entry.compress_type=ZIP_STORED if source.suffix in ('.png','.jpg','.mp4','.mp3','.flac') else ZIP_DEFLATED
            dest.writestr(entry,source.read_bytes())
    with ZipFile(out) as archive:
        if archive.testzip() is not None:raise ValueError('Release archive validation failed')
        for member in archive.namelist():
            if member.startswith('/') or '..' in member.split('/'):raise ValueError(member)
        print(out,len(archive.namelist()),'files',out.stat().st_size,'bytes')


def package(folder,production=None):
    folder.mkdir(parents=True,exist_ok=True)
    tracked=subprocess.check_output(['git','ls-files','-z','skills/animation-styles'],cwd=ROOT)
    entries=[ROOT/f for f in tracked.decode().split('\0') if f]
    if SKILL/'SKILL.md' not in entries:raise ValueError('Run from the source repository')
    bundle(folder/'animation-styles.zip',[(p,p.relative_to(ROOT/'skills').as_posix()) for p in entries])
    if production:
        media=[(production/'原画'/(s+'.png'),'原画/'+s+'.png') for s in CELS]
        media.append((production/'混音.flac','混音.flac'))
        media.append((SHOTS/'orbit.py','工程/orbit.py'))
        for f in ('film.zh.json','film.en.json','zh.srt','en.srt'):
            media.append((SHOTS/f,f))
        for f in ('LICENSE','ARTWORK.md'):
            media.append((ROOT/f,f))
        media.append((SHOTS/'KIT.md','README.md'))
        bundle(folder/'lilac-orbit-source.zip',[(p,'lilac-orbit/'+s) for p,s in media])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    parser.add_argument('--production',type=Path,help='Optional local directory with rendered, mixed soundtrack and original cels')
    args=parser.parse_args()
    package(args.out,args.production)
