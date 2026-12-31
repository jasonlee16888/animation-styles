#!/usr/bin/env python3
"""Install fixed Kokoro CPU models locally. No download until a pack is explicitly selected."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
from urllib.request import urlopen

BASE=Path.home()/'.local/share/animation-styles/models'
CN='kokoro-multi-lang-v1_1'
JA='kokoro-ja'
URL='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/'
ASSETS={
    CN+'.tar.bz2':('https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/'+CN+'.tar.bz2',
        '6875844c082121da6e448dcb1e7f22f579042589e48611907a7d4913e88bed62'),
    'kokoro-v1.0.onnx':(URL+'kokoro-v1.0.onnx','beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a'),
    'voices-v1.0.bin':(URL+'voices-v1.0.bin','bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d')}


def fetch(name,folder,source):
    url,expected=ASSETS[name]
    dest=folder/name
    digest=sha256()
    print('Checking' if source else 'Downloading',name,flush=True)
    with ((source/name).open('rb') if source else urlopen(url,timeout=180)) as f, dest.open('xb') as out:
        while True:
            data=f.read(1024**2)
            if not data:break
            if out.tell()+len(data)>450*1024**2:
                raise ValueError('Unexpected model size')
            digest.update(data)
            out.write(data)
    if digest.hexdigest()!=expected:raise ValueError('Checksum mismatch for '+name)
    return dest


def unpack(file,stage):
    """Accept only regular files or directories inside the pinned model folder."""
    total=0
    with tarfile.open(file,mode='r|bz2') as archive:
        for member in archive:
            parts=Path(member.name).parts
            if not parts or parts[0]!=CN or '..' in parts or '\\' in member.name or ':' in member.name:
                raise ValueError('Unexpected model path')
            target=stage.joinpath(*parts)
            if member.isdir():
                target.mkdir(parents=True,exist_ok=True)
                continue
            total+=member.size
            if not member.isfile() or total>600*1024**2:
                raise ValueError('Unexpected archive entry')
            target.parent.mkdir(parents=True,exist_ok=True)
            with archive.extractfile(member) as src,target.open('xb') as dest:
                shutil.copyfileobj(src,dest)
    for name in ('model.onnx','voices.bin','tokens.txt','lexicon-zh.txt','lexicon-us-en.txt','espeak-ng-data'):
        if not (stage/CN/name).exists(): raise ValueError('Incomplete model pack')


def install(pack,root,source=None):
    if pack not in (CN,JA): raise ValueError('Unknown model pack')
    root.mkdir(parents=True,exist_ok=True)
    target=root/pack
    if os.path.lexists(target):
        if not target.is_dir() or target.is_symlink():raise ValueError('Choose a regular destination')
        print('Keeping existing folder',target)
        return
    with tempfile.TemporaryDirectory(dir=root) as temp:
        folder=Path(temp)
        if pack==CN:
            unpack(fetch(CN+'.tar.bz2',folder,source),folder)
        else:
            (folder/JA).mkdir()
            for name in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
                fetch(name,folder/JA,source)
        (folder/pack).rename(target)
    print('Installed',target)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pack',choices=['zh-en','ja','all'])
    p.add_argument('--out',type=Path,default=BASE,help='Custom model root. See references/voices.md for environment overrides.')
    p.add_argument('--from-dir',type=Path,help='Use previously downloaded files locally, with the same checksums')
    args=p.parse_args()
    if args.pack in ('zh-en','all'):install(CN,args.out,args.from_dir)
    if args.pack in ('ja','all'):install(JA,args.out,args.from_dir)


if __name__=='__main__':
    try: main()
    except (OSError,tarfile.TarError,ValueError) as e:sys.exit(str(e))
