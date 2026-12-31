"""Offline planning for providers with fixed length choices and frame-exact edits."""
import json
import math
import os
from pathlib import Path
from direction import film, join
from providers import ROUTES, build, required_seconds


def frame_spans(data, fps):
    """Round absolute cut points. Independent rounding causes cumulative drift."""
    now=0.
    previous=0
    if not math.isfinite(fps) or not 1<=fps<=240:
        raise ValueError("Choose a frame rate in 1..240")
    spans=[]
    for i,item in enumerate(data['shots'],1):
        duration=item['seconds']
        if type(duration) not in (float,int) or not 0<duration<=3600:
            raise ValueError(f'Shot {i} needs a positive duration up to 3600s')
        now+=duration
        end=round(now*fps)
        if end<=previous:
            raise ValueError(f'Shot {i} lasts less than a frame at {fps:g} fps')
        spans.append((previous,end))
        previous=end
    return spans


def prepare(data,provider,out,fps=24,characters=None,reference=None,native_audio=False):
    """Produce one redacted dry-run request per shot. No billing or connections."""
    directory=Path(out)
    if os.path.lexists(directory):
        raise FileExistsError(f'Choose a new plan directory. Already exists: {directory}')
    takes=film(data)
    spans=frame_spans(data,fps)
    settings=ROUTES[provider]
    durations=required_seconds(provider,bool(characters),bool(reference))
    layout=dict(style=takes[0]['style_id'],provider=provider,model=settings.model,
                ratio=takes[0]['ratio'],fps=fps,frames=spans[-1][1],
                edit_seconds=spans[-1][1]/fps,requested_seconds=0,shots=[])
    layout['native_audio']=native_audio
    requests={}
    for n,(take,(start,end)) in enumerate(zip(takes,spans),1):
        original=take['duration']
        length=next((d for d in durations if d>=original),None)
        if length is None:
            raise ValueError(f'Shot {n} is {original:g}s. Split the action into cuts of at most '
                             f'{max(durations)}s for {provider}, with handoff poses.')
        target=f'{n:03}'
        take.update(native_audio=native_audio,edit_seconds=original,duration=length,provider=provider,
                    character_images=len(characters or []),style_image=bool(reference))
        if length>original:
            tail=(f'在第 {original:g} 秒完成动作，末态保持至 {length} 秒，只保留自然余动。'
                  if take['language']=='zh' else
                  f'Finish at {original:g}s. Hold that pose with natural follow-through until {length}s.')
            take['prompt']=join(take['prompt'],tail)
            brief=(f'{original:g} 秒完成动作，保持。' if take['language']=='zh' else f'Finish by {original:g}s then hold.')
            take['compact']=join(take['compact'],brief)
        try:
            url,body=build(provider,take,characters=characters,reference=reference,native_audio=native_audio)
        except ValueError as e:
            raise ValueError(f'Shot {n}. {e}') from e
        requests[target+'.json']=take
        requests[target+'.preview.json']=dict(preview=True,provider=provider,url=url,body=body)
        layout['requested_seconds']+=length
        layout['shots'].append(dict(file=target+'.json',clip=target+'.mp4',
               start_frame=start,end_frame_exclusive=end,frames=end-start,edit_seconds=original,
               request_seconds=length,tail_seconds=round(length-original,7)))
    directory.mkdir(parents=True,exist_ok=False)
    for name,obj in {**requests,'timeline.json':layout}.items():
        with (directory/name).open('x',encoding='utf-8') as f:
            json.dump(obj,f,indent=2,ensure_ascii=False)
            f.write('\n')
    return layout
