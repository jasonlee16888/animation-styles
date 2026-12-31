"""Inspect a local installation without network calls, user files, or credentials."""
from importlib import metadata
from pathlib import Path
import re
import shutil
import subprocess
import sys

from style import ROOT, STYLES
from providers import ROUTES
from writer import WRITERS
from voices import ROUTES as SPEECH


def capability(tool, option, name):
    if not shutil.which(tool):
        return False
    try:
        proc = subprocess.run([tool, '-hide_banner', *option], stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=8)
        return proc.returncode == 0 and name in proc.stdout.split()
    except (OSError, subprocess.SubprocessError):
        return False


def report():
    required = {'Pillow': (9, 1), 'numpy': (1, 21)}
    packages = {}
    for name, minimum in required.items():
        try:
            version = metadata.version(name)
        except metadata.PackageNotFoundError:
            version = ''
        match = re.match(r'(\d+)\.(\d+)', version)
        packages[name] = {'version': version or None,
                          'meets_minimum': bool(match and tuple(map(int, match.groups())) >= minimum)}
    assets = ROOT/'assets'
    expected = [assets/folder/(group+'.png') for folder in ['art', 'proofs'] for group in 'ABCDEFGHIJ']
    expected += [assets/'gallery.html', *(assets/'films'/('yesterdays-post.'+s) for s in ('mp4','jpg','en.json'))]
    expected.extend(assets/'films'/('luna-'+sid+ext) for sid in ('H01','B03','H08') for ext in ('.jpg','.mp4'))
    expected.append(ROOT/'examples/luna/scene.py')
    for lang in ('zh','en','ja','story'):
        expected.extend([ROOT/'examples/luna'/f'dialogue.{lang}.json',assets/'films'/f'voices-{lang}.mp4'])
    auditions=[str(i) for i in range(103)]+SPEECH['kokoro-ja'].presets.split('|')
    expected.extend(assets/'voices'/(sid+'.mp3') for sid in auditions)
    missing = [p.relative_to(ROOT).as_posix() for p in expected if not p.is_file() or not p.stat().st_size]
    encoding = capability('ffmpeg', ['-encoders'], b'libx264')
    probe = capability('ffprobe', ['-version'], b'ffprobe')
    py = sys.version_info >= (3, 9)
    media = py and probe and encoding and all(p['meets_minimum'] for p in packages.values())
    return dict(offline=True, python=sys.version.split()[0], styles=len(STYLES),
                voice_samples=len(auditions),speech_routes=len(SPEECH),cloud_speech_routes=sum(r.mode=='cloud' for r in SPEECH.values()),
                video_routes=len(ROUTES), character_image_routes=sum(bool(r.cast_mode) for r in ROUTES.values()),
                writing_routes=len(WRITERS), missing_assets=missing,
                packages=packages, libx264=encoding, ffprobe=probe,
                text_preview=py and len(STYLES)==100, local_render_prerequisites=media)


def summary(info):
    yield f"百变动画屋 · {info['styles']} styles / {info['video_routes']} video routes / {info['writing_routes']} writing routes / {info['speech_routes']} speech routes / {info['voice_samples']} auditions"
    yield f"Python {info['python']} · offline text previews " + ('OK' if info['text_preview'] else 'check installation')
    yield 'Gallery files · ' + (', '.join(info['missing_assets'])+' missing' if info['missing_assets'] else 'OK')
    for name, pkg in info['packages'].items():
        yield f"{name} · {pkg['version'] or 'missing'}" + ('' if pkg['meets_minimum'] else ' · python3 -m pip install -r requirements.txt')
    for key in ('libx264','ffprobe'):
        yield key+' · '+('OK' if info[key] else 'install FFmpeg with libx264 and ffprobe on PATH')
    yield '仅离线检查。No credentials, API access or model availability checked.'
