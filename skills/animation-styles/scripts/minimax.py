#!/usr/bin/env python3
"""将一个 shot JSON 转成 MiniMax H3 文生视频请求。默认只在本机预览。"""

import sys
import json
from media import Problem
from providers import build


def payload(shot):
    return build('minimax',shot)[1]


if __name__ == '__main__':
    from studio import main
    import subprocess
    args=sys.argv[1:]
    if '--provider' in args or any(a.startswith('--provider=') for a in args):
        sys.exit('Use studio.py for other providers')
    if args and not args[0].startswith('-'):
        args.insert(0,'--shot')
    try:
        main(['video','--provider','minimax']+args)
    except (ValueError,TypeError,KeyError,Problem) as exc:
        sys.exit(str(exc))
    except (OSError,subprocess.SubprocessError):
        sys.exit('I/O error. Resume existing jobs by ID.')
