"""Bind dialogue to a cast once. Preview offline, then record, cache and mix individual takes."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import sys
import tempfile

from media import Problem
from voices import NARRATOR, ROUTES, plain, profile, request_spec, limited

RATE = 48000
MAX_LINES = 1200
KINDS = ('onscreen','offscreen','thought','narration')
SHAPES = ('closed','teeth','wide','open','round','small')


def digest(obj):
    canonical=json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
    return hashlib.sha256(canonical.encode()).hexdigest()


def voices(data,card=None):
    """A voice comes from one named person in the film or the user's character card."""
    from characters import cast_notes
    lang=data.get('language','zh')
    result={}
    for group in [data.get('characters',[]),card or []]:
        if group is None: continue
        if not isinstance(group,list): raise ValueError('Use an array for characters')
        cast_notes(group,lang)
        for entry in group:
            name=entry.get('name','').strip()
            if name.casefold()==NARRATOR: raise ValueError('Reserved speaker name @narrator')
            if 'voice' not in entry: continue
            name=plain(name,64,'a speaking character name')
            v=profile(entry['voice'],lang)
            if name in result and result[name]!=v:
                raise ValueError('Conflicting film and card voices for '+name)
            if any(n!=name and n.casefold()==name.casefold() for n in result):
                raise ValueError('Keep speaker spelling consistent between film and cast')
            result[name]=v
    if len(result)>3: raise ValueError('Match the same three character slots between the film and card')
    if 'narrator' in data: result[NARRATOR]=profile(data['narrator'],lang)
    return result


def line_specs(shot):
    items=shot.get('dialogue',[])
    if not isinstance(items,list) or len(items)>40:
        raise ValueError('Use up to 40 dialogue lines in each shot')
    previous=0.
    for i,row in enumerate(items,1):
        if not isinstance(row,dict) or set(row)-{'speaker','text','start','end','delivery','subtitle','kind','visemes'}:
            raise ValueError('Set voices only in the cast. Use speaker, text, start, end and optional kind, subtitle, delivery or visemes.')
        name=plain(row.get('speaker'),64,'speaker')
        kind=row.get('kind','narration' if name==NARRATOR else 'onscreen')
        if kind not in KINDS or (kind=='narration')!=(name==NARRATOR):
            raise ValueError('Use @narrator for narration. Choose onscreen, offscreen or thought for a named character.')
        text=plain(row.get('text'),600,'dialogue')
        delivery=plain(row['delivery'],300,'delivery') if row.get('delivery','')!='' else ''
        subtitle=plain(row['subtitle'],600,'translated caption') if row.get('subtitle','')!='' else ''
        start=limited(row.get('start',0),0,shot['seconds'],'start')
        end=limited(row.get('end',shot['seconds']),0,shot['seconds'],'end')
        if start<previous-1e-8 or end-start<.04999:
            raise ValueError(f'Line {i} needs a free interval of at least 50 ms. Use shot-relative seconds.')
        previous=end
        keys=row.get('visemes',[])
        if not isinstance(keys,list) or len(keys)>1200 or (keys and kind!='onscreen'):
            raise ValueError('Only on-screen dialogue accepts a list of mouth cues')
        at=-1.
        for key in keys:
            if not isinstance(key,list) or len(key)!=2 or key[1] not in SHAPES:
                raise ValueError('Use [line-relative seconds, mouth shape] pairs')
            value=limited(key[0],0,end-start,'mouth cue')
            if value<=at: raise ValueError('Place mouth cues in increasing time order')
            at=value
        yield dict(speaker=name,text=text,subtitle=subtitle,delivery=delivery,start=start,end=end,
                   kind=kind,visemes=keys)


def plan(data,fps=24,card=None):
    from direction import film
    from timeline import frame_spans
    if type(fps) is not int or not 1<=fps<=120: raise ValueError('Use an integer fps in 1..120')
    film(data)
    roster=voices(data,card)
    spans=frame_spans(data,fps)
    total=spans[-1][1]
    if total/fps>14400: raise ValueError('Split a project longer than four hours into reels')
    lines=[]
    usage={}
    for j,(item,span) in enumerate(zip(data['shots'],spans),1):
        try:
            for i,row in enumerate(line_specs(item),1):
                speaker=row['speaker']
                if speaker not in roster:
                    raise ValueError('Choose a voice in the cast for '+speaker)
                v=roster[speaker]
                k=v['provider']
                sid=digest(v)
                start=round(span[0]*RATE/fps)+round(row['start']*RATE)
                end=round(span[0]*RATE/fps)+round(row['end']*RATE)
                cut=round(span[1]*RATE/fps)
                if row['end']==item['seconds']: end=cut
                end=min(end,cut)
                if end<=start or (lines and start<lines[-1]['end_sample']):
                    raise ValueError('Line no longer fits after rounding the edit to frames')
                spec=request_spec(v,row['text'],row['delivery'])
                ident=f'{j:03d}-{i:02d}'
                # Speaker names, image style, shot numbers and edit times do not affect synthesized audio.
                key=digest(dict(version=1,provider=k,model=v['model'],voice=v['voice'],
                            locale=v['language'],body=spec,delivery=row['delivery']))
                lines.append(dict(index=len(lines)+1,shot=j,id=ident,speaker=speaker,text=row['text'],
                         subtitle=row['subtitle'],delivery=row['delivery'],voice_id=sid,
                         kind=row['kind'],visemes=row['visemes'],mode=ROUTES[k].mode,provider=k,
                         start_sample=start,end_sample=end,begin=round(start/RATE,6),
                         until=round(end/RATE,6),take=key,request=spec))
                u=usage.setdefault(k,dict(mode=ROUTES[k].mode,lines=0,characters=0))
                u['lines']+=1
                u['characters']+=len(row['text'])
        except ValueError as e:
            raise ValueError(f'Shot {j}. {e}') from e
    if not lines: raise ValueError('Add dialogue first. Older narration and caption fields stay silent.')
    if len(lines)>MAX_LINES: raise ValueError('Use up to 1200 lines per reel')
    return dict(format='animation-styles.dub.v1',preview=True,style=data['style'],fps=fps,
                frames=total,sample_rate=RATE,samples=round(total*RATE/fps),
                seconds=round(total/fps,7),voices=roster,usage=usage,lines=lines)


def _lock(folder,content):
    path=folder/'voices.lock.json'
    if path.is_symlink(): raise ValueError('Use a regular voice lock file')
    if path.is_file():
        if json.loads(path.read_text(encoding='utf-8'))!=content:
            raise ValueError('The cast or voice settings changed. Choose a new --out directory for this version.')
    else:
        with path.open('x',encoding='utf-8') as f:
            json.dump(content,f,ensure_ascii=False,indent=2)
            f.write('\n')


def source_file(folder,ident):
    if not folder or not folder.is_dir():
        raise ValueError('Use --recordings DIR to supply approved takes named by shot and line')
    matches=[folder/(ident+ext) for ext in ('.wav','.flac','.mp3') if (folder/(ident+ext)).is_file()]
    if len(matches)!=1 or matches[0].is_symlink() or matches[0].stat().st_size>32*1024**2:
        raise ValueError('Provide one regular recording under 32 MiB named '+ident+'.wav, .flac or .mp3')
    return matches[0]


def _checked_dir(path):
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ValueError('Choose a regular output directory')
    path.mkdir(mode=0o700,parents=True,exist_ok=True)
    return path


def _raw(cache,key):
    result=cache/(key+'.take')
    if result.is_symlink() or (result.exists() and not result.is_file()):
        raise ValueError('Invalid file in the takes directory')
    return result


def _acquire(line,v,file,retry):
    """Leave an uncertainty marker *before* an external request so a crash cannot bill twice on resume."""
    import speech_io
    if file.exists():
        if not 32<=file.stat().st_size<=speech_io.MAX_BYTES:
            raise Problem('Invalid cached take. Inspect '+file.name)
        return file.read_bytes(), True
    cloud=line['mode']=='cloud'
    marker=file.with_suffix('.pending')
    if cloud:
        if marker.is_symlink(): raise Problem('Invalid pending marker')
        if marker.exists():
            if retry!=line['index']:
                raise Problem(f"Unconfirmed request for line {line['index']}. Check the service first. "
                              "Only authorize --retry-line N if another charge is acceptable.")
            marker.unlink()
        with marker.open('x',encoding='ascii') as f:
            f.write(str(line['index'])+'\n')
            f.flush()
            os.fsync(f.fileno())
    raw=speech_io.take(v,line['text'],line['delivery'])
    with tempfile.NamedTemporaryFile(dir=file.parent,delete=False) as tmp:
        tmp.write(raw)
    try:
        os.link(tmp.name,file)
    finally:
        os.unlink(tmp.name)
    if cloud: marker.unlink()
    return raw,False


def render(layout,folder,*,submit=False,recordings=None,takes=None,line=None,retry=None,fit=1.0,
           video=None,music=None,effects=None,music_db=-12.,effects_db=-6.,duck_db=10.,burn=False,subtitle_font=None,speaker_labels=False):
    """New final mix, or a single audition. The same folder can resume interrupted work."""
    import speech_io
    import soundtrack
    limited(fit,1.,1.25,'maximum time compression')
    limited(duck_db,0,30,'music ducking')
    limited(music_db,-60,6,'music level')
    limited(effects_db,-60,6,'effects level')
    if line is not None and not 1<=line<=len(layout['lines']): raise ValueError('Invalid audition line number')
    selected=layout['lines'] if line is None else [layout['lines'][line-1]]
    if retry is not None and (not submit or not any(l['index']==retry and l['mode']=='cloud' for l in selected)):
        raise ValueError('--retry-line needs an explicitly submitted cloud line')
    if line and (video or music or effects): raise ValueError('Use the complete mix for video, music and effects')
    if burn and not video: raise ValueError('Use --burn together with --video')
    pending={}
    folder=Path(folder).absolute()
    if folder.is_symlink() or (folder.exists() and not folder.is_dir()): raise ValueError('Choose an output directory')
    if not line and any(os.path.lexists(folder/name) for name in soundtrack.OUTPUTS):
        raise FileExistsError('A mix already exists. Use a new --out with --takes pointing to the previous takes directory.')
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'): raise ValueError('Install FFmpeg and ffprobe first')
    font=soundtrack.preflight(layout,video,music,effects,burn,subtitle_font,speaker_labels)
    cache=Path(takes).absolute() if takes else folder/'takes'
    if cache.is_symlink(): raise ValueError('Use a regular takes directory')
    for row in selected:
        if row['mode']=='recorded':
            source_file(recordings,row['id'])
            continue
        path=_raw(cache,row['take'])
        if path.is_file(): continue
        if row['mode']=='cloud':
            if not submit: raise ValueError('Online speech requires --submit. Use a local voice with --render.')
            if path.with_suffix('.pending').exists() and retry!=row['index'] and row['take'] not in pending:
                raise Problem(f"Line {row['index']} has an uncertain previous request. Check service history before --retry-line N.")
        pending[row['take']]=row
        speech_io.check_setup(layout['voices'][row['speaker']])
    _checked_dir(folder)
    _lock(folder,layout['voices'])
    _checked_dir(cache)
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        work=Path(tmp)
        ready=[]
        # Do not request subsequent lines when an earlier line does not fit the edit.
        for row in selected:
            v=layout['voices'][row['speaker']]
            try:
                if row['mode']=='recorded':
                    raw=source_file(recordings,row['id']).read_bytes()
                    cached=False
                else:
                    raw,cached=_acquire(row,v,_raw(cache,row['take']),retry)
                ready.append(soundtrack.prepare(work,row,v,raw,cached,fit,audition=bool(line)))
            except (ValueError,Problem) as e:
                raise Problem(f"Line {row['index']} ({row['speaker']}, {row['id']}). {e}") from e
        if line:
            demos=_checked_dir(folder/'auditions')
            name=f"{line:03d}-{ready[0]['audio_sha256'][:12]}.wav"
            output=demos/name
            if not output.exists(): os.link(work/(selected[0]['id']+'.wav'),output)
            elif output.is_symlink() or output.read_bytes()!=(work/(selected[0]['id']+'.wav')).read_bytes():
                raise ValueError('Existing audition differs. Choose another directory.')
            return output
        soundtrack.finish(work,layout,ready,video,music,effects,music_db,effects_db,duck_db,font,speaker_labels)
        for key in soundtrack.OUTPUTS:
            if not (work/key).is_file(): continue
            os.link(work/key,folder/key)
        return folder/('dubbed.mp4' if video else 'mix.wav')


def parser(add):
    p=add('voices','List local and cloud voice adapters, example voice IDs and configuration')
    p.add_argument('--json',action='store_true')
    p.add_argument('--samples',choices=['zh','ja','en','all'],help='List packaged audio previews by language')
    p=add('dub','Preview exact dialogue timings. Render locally or explicitly authorize cloud speech.')
    p.add_argument('--film',type=Path,required=True)
    p.add_argument('--cast',type=Path,help='Reusable character card with optional voice settings')
    p.add_argument('--fps',type=int,default=24)
    p.add_argument('--out',type=Path,help='New mix directory. Offline preview writes a new .json file instead.')
    p.add_argument('--line',type=int,help='Audition one numbered line and cache the result for the final mix')
    p.add_argument('--takes',type=Path,help='Reuse a prior takes directory. Never share private takes.')
    p.add_argument('--recordings',type=Path,help='Approved WAV/MP3/FLAC recordings such as 001-01.wav')
    p.add_argument('--video',type=Path,help='Matching picture edit. Replaces all original sound.')
    p.add_argument('--burn',action='store_true',help='Render dialogue on the picture instead of soft captions')
    p.add_argument('--subtitle-font',help='Family name for --burn. Check every glyph before requesting speech.')
    p.add_argument('--speaker-labels',action='store_true',help='Add speaker names in brackets before captions')
    p.add_argument('--music',type=Path,help='Approved music bed, once from time zero')
    p.add_argument('--effects',type=Path,help='Approved effects stem, once from time zero')
    p.add_argument('--music-db',type=float,default=-12)
    p.add_argument('--effects-db',type=float,default=-6)
    p.add_argument('--duck-db',type=float,default=10,help='Extra music attenuation while speaking')
    p.add_argument('--fit',type=float,default=1.,help='Maximum pitch-preserving speedup, 1..1.25. Default 1 never rushes dialogue.')
    p.add_argument('--retry-line',type=int,help='Allow one retry only after checking the provider for an uncertain charge')
    choice=p.add_mutually_exclusive_group()
    choice.add_argument('--render',action='store_true',help='Only local, recorded or already cached takes')
    choice.add_argument('--submit',action='store_true',help='Authorize all uncached cloud lines selected here. May incur charges.')


def cli(args,read_json,dump):
    if args.command=='voices':
        if args.samples:
            data=[]
            for sid in [str(i) for i in range(103)]+ROUTES['kokoro-ja'].presets.split('|'):
                route='kokoro' if sid.isdigit() else 'kokoro-ja'
                locale=profile(dict(provider=route,voice=sid))['language']
                if args.samples in ('all',locale[:2]):
                    data.append(dict(provider=route,voice=sid,language=locale,file='assets/voices/'+sid+'.mp3'))
            if args.json: dump(data)
            else:
                for v in data: print(v['language'],v['provider']+':'+v['voice'],v['file'])
        elif args.json: dump({k:r.public() for k,r in ROUTES.items()})
        else:
            for k,r in ROUTES.items():
                print(f"{k:16} {r.mode:8} {r.title:26} {r.presets.split('|')[0]:24} {r.needs}")
        return
    layout=plan(read_json(args.film),args.fps,args.card_entries)
    if not args.render and not args.submit:
        if args.out and args.out.suffix.lower()!='.json':
            raise ValueError('Preview to a new .json path. For a mix folder select --render or --submit.')
        if args.line is not None:
            if not 1<=args.line<=len(layout['lines']): raise ValueError('Invalid audition line number')
            selected=layout['lines'][args.line-1]
            layout['lines']=[selected]
            layout['usage']={selected['provider']:dict(mode=selected['mode'],lines=1,characters=len(selected['text']))}
        dump(layout,args.out)
        return
    if not args.out or args.out.suffix.lower()=='.json':
        raise ValueError('Use --out DIR for auditions and mixes')
    print(render(layout,args.out,submit=args.submit,recordings=args.recordings,takes=args.takes,
                 line=args.line,retry=args.retry_line,fit=args.fit,video=args.video,music=args.music,
                 effects=args.effects,music_db=args.music_db,effects_db=args.effects_db,duck_db=args.duck_db,burn=args.burn,
                 subtitle_font=args.subtitle_font,speaker_labels=args.speaker_labels))
