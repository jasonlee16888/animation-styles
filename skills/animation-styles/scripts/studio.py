#!/usr/bin/env python3
"""Anime Studio · 百变动画屋 — direct a film, draft bespoke code, render locally or call a video service."""
import argparse
import dubbing
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from style import one, ROOT, STYLES
from direction import film, developer_brief
from providers import ROUTES, build
from writer import WRITERS, draft, payload
from cloud import Problem, generate
from characters import read_card, save_card, cues as cast_text, references as cast_pictures


def dump(data,dest=None):
    text=data if isinstance(data,str) else json.dumps(data,ensure_ascii=False,indent=2)
    if not dest:
        print(text)
        return
    dest=Path(dest)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('x',encoding='utf-8') as f: f.write(text.rstrip()+'\n')
    print(dest)


def read_json(file):
    value=json.loads(sys.stdin.read() if str(file)=='-' else Path(file).read_text(encoding='utf-8'))
    if not isinstance(value,dict): raise ValueError('Expected a JSON object')
    return value


def language(text,requested):
    if requested!='auto': return requested
    return 'zh' if re.search(r'[\u3400-\u9fff]',text) else 'en'


def attach_cast(data,args):
    card=getattr(args,'card_entries',None)
    if card:
        cast=cast_text(card)
        roster=dubbing.voices(data,card)
        missing=set(roster)-{e.get('name') for e in cast}-{'@narrator'}
        if missing:
            raise ValueError('The card would remove speaking characters. Match the film cast first.')
        for member in cast:
            if member.get('name') in roster: member['voice']=roster[member['name']]
        data=dict(data,characters=cast)
    return data


def image_list(args,lang):
    if args.character and args.cast: raise ValueError("Choose --character or --cast")
    return args.character or cast_pictures(getattr(args,'card_entries',[]),lang)


def make_film(args):
    if args.film:
        if args.style or args.scene: raise ValueError("Use either --film or STYLE SCENE")
        data=attach_cast(read_json(args.film),args)
        film(data)
        return data
    if not args.style or not args.scene: raise ValueError("Provide STYLE and SCENE or a --film file")
    s=one(args.style)
    entry={'scene':args.scene,'seconds':args.seconds,'camera':args.camera}
    if args.beat: entry['beats']=args.beat
    if args.physics is not None: entry['physics']=args.physics
    return attach_cast({'style':s['id'],'language':language(args.scene,args.lang),'ratio':args.ratio,
            'anchor':args.anchor,'treatment':args.treatment,'negative':args.negative,'shots':[entry]},args)


def reference(style,dest,proof=False):
    """Unpack one reference tile, respecting actual sheet dimensions. Never send an entire sheet."""
    from movie import ffmpeg,probe
    sheet=ROOT/'assets'/('proofs' if proof else 'art')/(style['id'][0]+'.png')
    if dest.suffix.lower()!='.png' or os.path.lexists(dest): raise ValueError("Use a new .png path")
    info=probe(sheet)['streams'][0]
    w,h=info['width'],info['height']
    col,row=(int(style['id'][1:])-1)%5,(int(style['id'][1:])-1)//5
    x,y=round(w*col/5)+3,round(h*row/2)+3
    dx,dy=round(w*(col+1)/5)-3-x,round(h*(row+1)/2)-3-y
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        result=Path(tmp)/'tile.png'
        subprocess.run(ffmpeg()+['-i',str(sheet),'-vf',f'crop={dx}:{dy}:{x}:{y}:exact=1',
                                 '-frames:v','1',str(result)],check=True)
        os.link(result,dest)
    return dest


def choose_shot(args):
    if args.shot:
        if args.style or args.scene or args.film: raise ValueError("Use --shot alone as input")
        row=read_json(args.shot)
        if not row.get('prompt'): raise ValueError('Missing prompt. Use the brief command first.')
        return row
    rows=film(make_film(args))
    if len(rows)>1 and not args.index: raise ValueError("Choose a single shot with --index 1, --index 2, etc.")
    index=args.index if args.index is not None else 1
    if not 1<=index<=len(rows): raise ValueError("Shot index out of range")
    return rows[index-1]


def do_video(args):
    if args.resume is not None:
        if any([args.first,args.reference,args.style_ref,args.style,args.scene,args.film,args.shot,args.index,args.cast,args.character]):
            raise ValueError('Resume only needs --provider, --resume and --out')
        if not args.out: raise ValueError("Choose --out FILE.mp4")
        print(generate(args.provider,args.out,task=args.resume,timeout=args.timeout,native_audio=args.native_audio))
        return
    shot=choose_shot(args)
    key=args.provider
    if shot.get('provider') and shot['provider']!=key:
        raise ValueError('This shot was timed for a different provider. Run prepare for the selected provider.')
    ref=args.reference
    cast=image_list(args,shot.get('language','zh'))
    if args.shot and args.cast and not args.card_entries:
        raise ValueError('Empty cast for this shot')
    if args.shot and args.cast and 'character_images' not in shot:
        raise ValueError('Use --cast with --film or prepare the shot with this cast first')
    if 'character_images' in shot and shot['character_images']!=len(cast):
        raise ValueError("This shot expects the character images used during prepare. Repeat the matching --cast or --character options.")
    if 'style_image' in shot and shot['style_image']!=bool(args.reference or args.style_ref):
        raise ValueError("Use the same --style-ref or --reference choice as during prepare")
    with tempfile.TemporaryDirectory() as tmp:
        if args.style_ref:
            if ROUTES[key].cast_mode!='refs': raise ValueError("Use a provider with appearance-reference support")
            ref=reference(one(shot['style_id']),Path(tmp)/'reference.png',args.style_ref=='proof')
        if args.submit:
            if not args.out: raise ValueError('Choose --out FILE.mp4')
            print(generate(key,args.out,shot=shot,first=args.first,reference=ref,characters=cast,timeout=args.timeout,native_audio=args.native_audio))
        else:
            if args.out and args.out.suffix.lower()!='.json':
                raise ValueError("Offline preview saves .json only. Paid generation requires --submit and a new .mp4 file.")
            url,body=build(key,shot,first=args.first,reference=ref,characters=cast,native_audio=args.native_audio)
            dump({'preview':True,'provider':key,'key_variable':ROUTES[key].key,'url':url,'body':body},args.out)


def do_code(args):
    if args.story:
        if args.style or args.scene: raise ValueError("Use either --story or STYLE SCENE")
        from story import load
        data=load(args.story)
    else:
        if not (args.style and args.scene): raise ValueError("Provide STYLE SCENE, --story, or use brief for a custom animation")
        from story import plan
        data=plan(args.scene,args.style,args.seconds,args.ratio,subject=args.subject,world=args.world,action=args.action,camera=args.camera)
    if args.plan:
        dump(data,args.plan)
    if args.srt:
        from movie import captions
        captions(data,args.srt)
    if args.out:
        from movie import encode
        print(encode(data,args.out,args.width,args.fps))
    elif not args.plan: dump(data)


def common(p):
    p.add_argument('style',nargs='?',help='A01–J10 or style name')
    p.add_argument('scene',nargs='?',help='Your story, in your own words')
    p.add_argument('--seconds',type=float,default=5)
    p.add_argument('--ratio',default='16:9')
    p.add_argument('--out',type=Path)


def resolution(p):
    p.add_argument('--width',type=int,default=960)
    p.add_argument('--fps',type=int,default=24)


def card_options(p):
    p.add_argument('--cast',type=Path,help='Local cast.json card. Video submission sends its images only on a supported route.')
    p.add_argument('--character',action='append',help='Character PNG/JPEG. Repeat for up to three pictures instead of --cast.')


def direction(p):
    common(p)
    p.add_argument('--film',type=Path,help='Director JSON with a single global style and a shots array')
    p.add_argument('--anchor',default='',help='Subject design reused across the film')
    p.add_argument('--treatment',default='',help='Additional global art direction')
    p.add_argument('--camera',default='',help='Replace the default camera direction')
    p.add_argument('--physics',help='Replace default physical cues (use an empty string for none)')
    p.add_argument('--beat',action='append',help='Repeat for each chronological pose')
    p.add_argument('--negative',default='')
    p.add_argument('--lang',choices=['auto','zh','en'],default='auto')


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    sub=parser.add_subparsers(dest='command',required=True)
    def add(name,help_text):
        return sub.add_parser(name,help=help_text,allow_abbrev=False)
    dubbing.parser(add)
    p=add('doctor','Check local assets and render dependencies offline')
    p.add_argument('--json',action='store_true')
    p=add('providers','List video and writing providers. Offline.')
    p.add_argument('--json',action='store_true')
    p=add('reference','Export one artwork tile for visual review')
    p.add_argument('style')
    p.add_argument('--proof',action='store_true')
    p.add_argument('--out',type=Path,required=True)
    p=add('cast','Create a reusable local cast card with optional still pictures')
    p.add_argument('--name',action='append',required=True)
    p.add_argument('--traits',action='append',default=[])
    p.add_argument('--voice',action='append',default=[],help='Optional PROVIDER:VOICE_ID per name, in order')
    p.add_argument('--image',action='append',default=[])
    p.add_argument('--out',type=Path,required=True)
    p=add('brief','Create detailed prompts for agents, video, custom Python, or vector storyboards')
    direction(p)
    resolution(p)
    p.add_argument('--to',choices=('agent','video','python','film','story'),default='agent')
    p.add_argument('--engine',default='Python / Pillow')
    p.add_argument('--cast',type=Path,help='Local cast card. Writing APIs receive text details only.')
    p.add_argument('--writer',choices=WRITERS)
    p.add_argument('--model')
    p.add_argument('--submit',action='store_true',help='Send to one explicitly chosen writing provider')
    p=add('video','Preview one provider request, submit it or resume by ID')
    direction(p)
    p.add_argument('--provider',choices=ROUTES,required=True)
    p.add_argument('--shot',type=Path,help='One compiled shot JSON from brief --to video')
    p.add_argument('--index',type=int)
    p.add_argument('--timeout',type=int,default=1200)
    card_options(p)
    p.add_argument('--native-audio',action='store_true',help='Opt in to provider audio and share spoken text on supported video routes')
    image=p.add_mutually_exclusive_group()
    image.add_argument('--first',help='First-frame PNG, JPEG or HTTPS URL for a compatible provider')
    image.add_argument('--reference',help='Appearance-reference image from this project')
    image.add_argument('--style-ref',choices=('art','proof'),help='Use one catalog tile as appearance reference')
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--submit',action='store_true',help='Send one potentially billable request')
    mode.add_argument('--resume',metavar='TASK_ID',help='Poll only. No resubmission.')
    p=add('code','Local vector motion test. For original scenes, use brief and render.py --scene.')
    common(p)
    resolution(p)
    p.add_argument('--story',type=Path,help='Validated local storyboard JSON')
    p.add_argument('--subject')
    p.add_argument('--world')
    p.add_argument('--action')
    p.add_argument('--camera',choices=['auto','locked','follow','push','pull','pan'])
    p.add_argument('--plan',type=Path,help='Write a reusable local storyboard')
    p.add_argument('--srt',type=Path,help='Export captions from a storyboard')
    p=add('prepare','Plan a full edit for one provider, padding fractional shot lengths. Offline.')
    p.add_argument('--film',type=Path,required=True)
    card_options(p)
    p.add_argument('--native-audio',action='store_true',help='Opt in to provider audio and share spoken text on supported video routes')
    opts=p.add_mutually_exclusive_group()
    opts.add_argument('--reference',help='Your style guide PNG/JPEG or HTTPS URL')
    opts.add_argument('--style-ref',choices=('art','proof'))
    p.add_argument('--provider',choices=ROUTES,required=True)
    p.add_argument('--fps',type=int,default=24)
    p.add_argument('--out',type=Path,required=True,help='New directory for individual shot specs and previews')
    p=add('assemble','Join clips, optionally with a supplied soundtrack and soft or burned subtitles')
    p.add_argument('clips',nargs='+',type=Path)
    p.add_argument('--film',type=Path,help='Conform each clip to the cut points and aspect of this director JSON')
    p.add_argument('--ratio',default='16:9')
    resolution(p)
    sound=p.add_mutually_exclusive_group()
    sound.add_argument('--audio',type=Path)
    sound.add_argument('--keep-audio',action='store_true',help='Keep sound from each input clip')
    p.add_argument('--srt',type=Path)
    p.add_argument('--burn',action='store_true')
    p.add_argument('--subtitle-font',help='Font family for --burn')
    p.add_argument('--out',type=Path,required=True)
    p=add('captions','Write a UTF-8 SRT from caption or narration fields in film JSON')
    p.add_argument('film',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p=add('frame','Extract the first or last frame, or a frame at a given time in seconds')
    p.add_argument('video',type=Path)
    p.add_argument('--at',default='last',help='first, last, or seconds')
    p.add_argument('--out',type=Path,required=True)
    p=add('review','Decode a film and compare opening, motion and end samples with the same reference')
    p.add_argument('video',type=Path)
    p.add_argument('--film',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p=add('inspect','Report stream metadata')
    p.add_argument('video',type=Path)
    args=parser.parse_args(argv)
    args.card_entries=read_card(args.cast) if getattr(args,'cast',None) else []
    if args.command in ('dub','voices'):
        dubbing.cli(args,read_json,dump)
    elif args.command=='doctor':
        from check_setup import report,summary
        info=report()
        if args.json: dump(info)
        else: print('\n'.join(summary(info)))
    elif args.command=='cast':
        print(save_card(args.name,args.traits,args.image,args.out,args.voice))
    elif args.command=='providers':
        if args.json:
            dump({'video':{k:s.public() for k,s in ROUTES.items()},'writers':{k:v[0] for k,v in WRITERS.items()},'speech':{k:r.public() for k,r in dubbing.ROUTES.items()}})
        else:
            for k,s in ROUTES.items():
                d=s.durations
                times=f'{d[0]}–{d[-1]}' if len(d)>4 else ','.join(map(str,d))
                print(f"{k:20} {s.name:28} {times+'s':10} {s.media or 'text':6} {s.key}")
            print('Writing models  '+', '.join(WRITERS))
            print('Speech routes   '+', '.join(dubbing.ROUTES))
    elif args.command=='reference':
        print(reference(one(args.style),args.out,args.proof))
    elif args.command=='brief':
        data=make_film(args)
        if args.to=='video':
            if args.submit or args.writer: raise ValueError("Use video to send a compiled shot")
            rows=film(data)
            if len(rows)>1 and args.out:
                args.out.mkdir(parents=True,exist_ok=False)
                for n,r in enumerate(rows): dump(r,args.out/f'{n+1:03}.json')
            else: dump(rows[0] if len(rows)==1 else rows,args.out)
        else:
            brief=developer_brief(data,args.to,args.engine,args.width,args.fps)
            if args.writer or args.model or args.submit:
                if not args.writer or not args.model or args.to=='agent':
                    raise ValueError('Use --writer, --model and --to python, story or film')
                if args.submit:
                    if not args.out: raise ValueError('Choose a new draft file with --out')
                    print(draft(args.writer,args.model,brief,args.to,data,args.out))
                else:
                    url,_,body=payload(args.writer,args.model,brief)
                    dump({'preview':True,'url':url,'body':body},args.out)
            else: dump(brief,args.out)
    elif args.command=='video': do_video(args)
    elif args.command=='code': do_code(args)
    elif args.command=='prepare':
        from timeline import prepare
        data=attach_cast(read_json(args.film),args)
        images=image_list(args,data.get('language','zh'))
        with tempfile.TemporaryDirectory() as tmp:
            ref=args.reference
            if args.style_ref:
                ref=reference(one(data['style']),Path(tmp)/'reference.png',args.style_ref=='proof')
            plan=prepare(data,args.provider,args.out,args.fps,images,ref,native_audio=args.native_audio)
        print(f"Offline plan · {len(plan['shots'])} shots · {plan['edit_seconds']:g}s edit · "
              f"{plan['requested_seconds']}s to request · {args.out/'timeline.json'}")
    elif args.command=='assemble':
        from movie import assemble
        print(assemble(args.clips,args.out,audio=args.audio,keep_audio=args.keep_audio,subtitle_font=args.subtitle_font,srt=args.srt,burn=args.burn,width=args.width,ratio=args.ratio,fps=args.fps,film_data=read_json(args.film) if args.film else None))
    elif args.command=='review':
        from review import review
        print(review(args.video,read_json(args.film),args.out))
    elif args.command=='frame':
        from review import still
        print(still(args.video,args.out,args.at))
    elif args.command=='captions':
        from movie import captions
        data=attach_cast(read_json(args.film),args)
        film(data)
        captions(data,args.out)
    else:
        from movie import probe
        dump(probe(args.video))


if __name__=='__main__':
    try: main()
    except (Problem,ValueError,TypeError,KeyError,FileExistsError,FileNotFoundError) as exc: sys.exit(str(exc))
    except ModuleNotFoundError: sys.exit('Missing Python package. Run python3 scripts/studio.py doctor and install requirements.txt in the same environment.')
    except SyntaxError: sys.exit('Generated source was incomplete or invalid. Review the draft.')
    except (OSError,subprocess.SubprocessError): sys.exit("I/O or encoder failure. Check the paths and resume existing jobs before resubmitting.")
    except KeyboardInterrupt: sys.exit("Interrupted locally. Resume existing tasks by ID.")
