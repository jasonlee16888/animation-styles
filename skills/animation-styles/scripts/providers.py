"""Documented API routes. Capabilities are the intentionally supported subset of each API."""
from dataclasses import dataclass, asdict
from pathlib import Path
import base64
import os
from characters import verify_image
import re
from urllib.parse import urlsplit

PAIR=('16:9','9:16')
THREE=PAIR+('1:1',)
FIVE=THREE+('4:3','3:4')
SIX=FIVE+('21:9',)
EIGHT=SIX+('2:3','3:2')
ALI_DOC='https://help.aliyun.com/zh/model-studio/'
ALI_PATH='/api/v1/services/aigc/video-generation/video-synthesis'
ARK='https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks'
KBASE='https://api-singapore.klingai.com'
VIDU='https://api.vidu.cn/ent/v2'
TENCENT='https://tokenhub.tencentmaas.com/v1/wand/hunyuan-video'
PIX='https://app-api.pixverse.ai/openapi/v2/video'
ZHIPU='https://open.bigmodel.cn/api/paas/v4'
RUNWAY='https://api.dev.runwayml.com/v1'
PIKA='https://api.dev.pika.art/v1/media'
FAL='https://queue.fal.run'
REPLICATE='https://api.replicate.com/v1'
MINIMAX='https://api.minimax.io/v2'
XAI='https://api.grok.com/v1/videos'
REGIONS=('cn-beijing','ap-southeast-1','ap-northeast-1','eu-central-1','us-east-1','cn-hongkong')
DIM={'16:9':'1280x720','9:16':'720x1280','1:1':'720x720','3:2':'1080x720','2:3':'720x1080'}


@dataclass(frozen=True)
class Route:
    name:str
    model:str
    key:str
    submit:str
    durations:tuple
    ratios:tuple
    doc:str
    media:str=''  # first, both, url (https first-frame only)
    limit:int=0
    cast_mode:str=''  # refs = named characters and optional style. asset = single subject only.
    def public(self):
        return {k:v for k,v in asdict(self).items() if k!='submit'}


def span(lo,hi):
    return tuple(range(lo,hi+1))


ROUTES={
    'kling':Route('Kling 3.0 · 可灵','kling-3.0','KLING_API_KEY',KBASE+'/text-to-video/kling-3.0',
        span(3,15),THREE,'https://kling.ai/document-api/api/video/3-0-omni/text-to-video','first',2500),
    'kling-omni':Route('Kling 3.0 Omni · 可灵','kling-3.0-omni','KLING_API_KEY',KBASE+'/omni-video/kling-3.0-omni',
        span(3,15),THREE,'https://kling.ai/document-api/api/video/3-0-omni/video-omni','both',2500,'refs'),
    'kling-4-omni':Route('Kling 4.0 Omni · 可灵','kling-4.0','KLING_API_KEY',KBASE+'/omni-video/kling-4.0',
        span(3,30),THREE+('21:9',),'https://kling.ai/document-api/api/video/4-0','both',10000,'refs'),
    'happywan':Route('HappyWan','happywan','DASHSCOPE_API_KEY','ali',
        span(2,45),SIX,ALI_DOC+'happywan-video-generation-api-reference','both',25000,'refs'),
    'happywan-prime':Route('HappyWan Prime','happywan-prime','DASHSCOPE_API_KEY','ali',
        span(2,45),SIX,ALI_DOC+'happywan-video-generation-api-reference','both',25000,'refs'),
    'wan':Route('Wan 2.7 · 通义万相','wan2.7-t2v','DASHSCOPE_API_KEY','ali',
        span(2,15),FIVE,ALI_DOC+'text-to-video-api-reference','',1500),
    'happyhorse':Route('HappyHorse 1.1','happyhorse-1.1-t2v','DASHSCOPE_API_KEY','ali',
        span(3,15),SIX,ALI_DOC+'happyhorse-text-to-video-api-reference','',2500),
    'kling-cn':Route('Kling 3.0 · 百炼','kling/kling-v3-video-generation','DASHSCOPE_API_KEY','ali',
        span(3,15),THREE,ALI_DOC+'kling-video-generation-api-reference/','url',2500),
    'kling-v4':Route('Kling 4.0 · 百炼','kling/kling-v4-video-generation','DASHSCOPE_API_KEY','ali',
        span(3,30),THREE+('21:9',),ALI_DOC+'kling-video-generation-api-reference/','url',2500),
    'seedance':Route('Seedance 2.6 · 豆包','doubao-seedance-2-6-261215','ARK_API_KEY',ARK,
        span(4,30),SIX,'https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh','both',0,'refs'),
    'seedance-2.5':Route('Seedance 2.5','doubao-seedance-2-5-260628','ARK_API_KEY',ARK,
        span(4,30),SIX,'https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh','both',0,'refs'),
    'minimax':Route('MiniMax H3 · 海螺','MiniMax-H3','MINIMAX_API_KEY',MINIMAX+'/video_generation',
        span(4,15),SIX,'https://platform.minimax.io/docs/api-reference/video-generation-v2-create'),
    'minimax-fast':Route('MiniMax H3 Highspeed','MiniMax-H3-Highspeed','MINIMAX_API_KEY',MINIMAX+'/video_generation',
        span(4,15),SIX,'https://platform.minimax.io/docs/api-reference/video-generation-v2-create'),
    'vidu':Route('Vidu Q3 Pro','viduq3-pro','VIDU_API_KEY',VIDU+'/text2video',
        span(1,16),FIVE,'https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video','',20000),
    'vidu-turbo':Route('Vidu Q3 Turbo','viduq3-turbo','VIDU_API_KEY',VIDU+'/text2video',
        span(1,16),FIVE,'https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video','ref',20000,'refs'),
    'pixverse':Route('PixVerse V7','v7','PIXVERSE_API_KEY',PIX+'/text/generate',
        span(3,60),EIGHT,'https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0','',2048),
    'pixverse-v6':Route('PixVerse V6','v6','PIXVERSE_API_KEY',PIX+'/text/generate',
        span(1,15),EIGHT,'https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0','',2048),
    'hunyuan':Route('Hunyuan 1.5 · 混元','hy-video-v1.5','TOKENHUB_API_KEY',TENCENT+'/generation',
        (5,),FIVE,'https://cloud.tencent.com/document/product/1823/137202','first'),
    'cogvideo':Route('CogVideoX-3 · 智谱','cogvideox-3','ZHIPU_API_KEY',ZHIPU+'/videos/generations',
        (5,10),THREE,'https://docs.bigmodel.cn/api-reference/模型-api/视频生成异步','url'),
    'runway':Route('Runway Gen-4.5','gen4.5','RUNWAYML_API_SECRET',RUNWAY+'/text_to_video',
        span(2,10),PAIR,'https://docs.dev.runwayml.com/api/','first',1000),
    'veo':Route('Veo 3.1 · Vertex AI','veo-3.1-generate-001','GOOGLE_OAUTH_ACCESS_TOKEN','vertex',
        (4,6,8),PAIR,'https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/use-reference-images-to-guide-video-generation','local',0,'asset'),
    'gemini-omni':Route('Gemini Omni Flash','gemini-omni-1.2-flash','GEMINI_API_KEY','https://generativelanguage.googleapis.com/v1beta/interactions',
        span(3,15),PAIR,'https://aistudio.google.com/docs/omni','ref-local',0,'refs'),
    'grok':Route('Grok Imagine Video','grok-imagine-video-1.5','XAI_API_KEY',XAI+'/generations',
        span(1,15),EIGHT,'https://docs.x.ai/developers/model-capabilities/video/generation'),
    'pika':Route('Pika 2.5','pika-2.5','PIKA_API_KEY',PIKA+'/pika/pika-2.5/text-to-video',
        (5,10),THREE+('4:3','4:5','5:2'),'https://dev.pika.art/models/pika/pika-2.5/text-to-video'),
    'luma':Route('Luma Ray 3.2','ray-3.2','LUMA_AGENTS_API_KEY','https://agents.lumalabs.ai/v1/generations',
        (5,10),PAIR,'https://docs.agents.lumalabs.ai/guides/videos/generation/'),
    'ltx':Route('LTX 2.5 Pro','ltx-2-5-pro','LTX_API_KEY','https://api.ltx.io/v2/text-to-video',
        (6,8,10),THREE+('3:2','2:3'),'https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-text-to-video/'),
    'fal-kling':Route('Kling v3 Standard · fal','fal-ai/kling-video/v3/standard/text-to-video','FAL_KEY',
        FAL+'/fal-ai/kling-video/v3/standard/text-to-video',span(3,15),THREE,'https://fal.ai/models/fal-ai/kling-video/v3/standard/text-to-video/api'),
    'replicate-hailuo':Route('Hailuo 2.3 · Replicate','minimax/hailuo-2.3','REPLICATE_API_TOKEN',
        REPLICATE+'/models/minimax/hailuo-2.3/predictions',(6,10),('16:9',),'https://replicate.com/minimax/hailuo-2.3/api/schema','url')
}


def endpoint(key,live=False):
    route=ROUTES[key]
    if route.submit=='ali':
        workspace=os.getenv('DASHSCOPE_WORKSPACE_ID','').strip()
        region=os.getenv('DASHSCOPE_REGION','cn-beijing').strip()
        if workspace and not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?',workspace):
            raise ValueError('DASHSCOPE_WORKSPACE_ID must be a single workspace identifier')
        if live and not workspace: raise ValueError("Set DASHSCOPE_WORKSPACE_ID")
        allowed=REGIONS
        if key.startswith('kling'): allowed=REGIONS[:1]
        elif key=='wan': allowed=REGIONS[:2]
        elif key=='happyhorse': allowed=REGIONS[:5]
        if region not in allowed: raise ValueError('DASHSCOPE_REGION must be one of '+', '.join(allowed))
        return 'https://'+(workspace or '{workspace}')+'.'+region+'.maas.aliyuncs.com'+ALI_PATH
    if route.submit=='vertex':
        project=os.getenv('GOOGLE_CLOUD_PROJECT','').strip()
        if project and not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,61}',project): raise ValueError("Invalid GOOGLE_CLOUD_PROJECT")
        if live and not project: raise ValueError('Set GOOGLE_CLOUD_PROJECT')
        return ('https://us-central1-aiplatform.googleapis.com/v1/projects/'+(project or '{project}')+
                '/locations/us-central1/publishers/google/models/'+route.model+':predictLongRunning')
    return route.submit


def picture(value,mode,preview,provider=''):
    if value is None: return None
    if isinstance(value,bytes):
        buf=value
    else:
        value=str(value)
        if '://' in value:
            url=urlsplit(value)
            if url.scheme!='https' or not url.hostname or url.username or url.password or any(c.isspace() for c in value):
                raise ValueError('Use a credential-free HTTPS image URL, or a local PNG/JPEG')
            if mode in ('local','ref-local'): raise ValueError('This route requires a local image')
            return '<https image URL>' if preview else value
        path=Path(value)
        if not path.is_file() or not 0<path.stat().st_size<10*1024**2:
            raise ValueError('Choose a local PNG or JPEG under 10 MiB')
        buf=path.read_bytes()
    if mode=='url': raise ValueError('This route accepts a public HTTPS image URL only')
    mime,(width,height)=verify_image(buf)
    if provider.startswith('kling'): limits=300,8000,2.5
    elif provider.startswith('seedance'): limits=300,6000,2.5
    elif provider.startswith('happywan'): limits=240,8000,8
    elif provider.startswith('vidu'): limits=128,36000000,4
    else: limits=None
    if limits:
        lo,hi,maxratio=limits
        if min(width,height)<lo or max(width,height)>hi or max(width/height,height/width)>maxratio:
            raise ValueError(f'{provider} image dimensions rejected ({width}×{height}). Check provider limits.')
    raw='<local image>' if preview else base64.b64encode(buf).decode('ascii')
    return f'data:{mime};base64,'+raw


def required_seconds(key,with_characters=False,with_style=False):
    route=ROUTES[key]
    if with_characters and not route.cast_mode:
        raise ValueError(f'{key} cannot use character reference images here. Use a textual design, a supported first frame, or choose a reference model.')
    if with_style and route.cast_mode!='refs':
        raise ValueError(f'{key} cannot accept a separate style image here.')
    if with_characters and key=='veo': return (8,)
    if (with_characters or with_style) and key=='vidu-turbo':return tuple(t for t in route.durations if t>=3)
    return route.durations


def image_refs(key,shot,first,reference,characters,live):
    route=ROUTES[key]
    zh=shot.get('language')=='zh'
    if len(characters)>3:raise ValueError('Use at most three character pictures')
    if first and (characters or reference):raise ValueError("Keep an opening frame and reference photos in separate requests")
    if first and route.media not in ('first','url','local','both'):
        raise ValueError(f'{key} has no opening-frame input here')
    if len(characters)>1 and route.cast_mode=='asset':
        raise ValueError('This adapter supports a single character with Veo. Use one image showing that subject.')
    notes=[]
    photos=[]
    def tag(n):
        if key.startswith('kling'):return '@image_'+str(n)
        return ('图' if zh else 'Image ')+str(n)
    for i,entry in enumerate(characters,1):
        if isinstance(entry,tuple):name,image=entry
        else:name,image=('',entry)
        who=name or (f'角色{i}' if zh else f'character {i}')
        notes.append(f'{tag(i)}对应{who}，保留其长相、轮廓和固有标记。' if zh else
                     f'{tag(i)} identifies {who}. Preserve their likeness, silhouette and markings.')
        photos.append(image)
    if characters:
        notes.append('按指定画风重绘角色。不照搬参考图的背景、动作或画风。只画本镜需要的角色。' if zh else
                     'Redraw the cast in the requested style. Ignore their original backgrounds, poses and rendering. Include only the cast needed here.')
    if reference:
        t=tag(len(photos)+1)
        notes.append(f'{t}只提供画风、色彩和材质，不引入该图中的角色、物件或剧情。' if zh else
                     f'{t} supplies style, colors and materials only. Omit its characters, props and scene.')
        photos.append(reference)
    if first: photos.append(first)
    assets=[picture(img,route.media,not live,key) for img in photos]
    if key=='vidu-turbo' and live and sum(map(len,assets))>19900000:
        raise ValueError('Vidu requires a request under 20 MB. Use smaller reference files.')
    return '\n'.join(notes),assets


NATIVE_AUDIO=frozenset(('happywan','happywan-prime','seedance','seedance-2.5','minimax','minimax-fast'))


def _native(shot):
    from dubbing import line_specs
    zh=shot.get('language')=='zh'
    lines=list(line_specs(dict(seconds=shot.get('edit_seconds',shot['duration']),dialogue=shot.get('dialogue',[]))))
    cue=('同期环境音和动作音效，无配乐。' if zh else 'Generate diegetic ambience and action sounds. No music.')
    if lines:
        cue+=('仅按以下时间说出原文，不朗读人名和时间。' if zh
              else 'Speak only the given text in its original language. Do not read speaker labels or timestamps.')
        for row in lines:
            label={'onscreen':'画内对白','offscreen':'画外对白','thought':'内心独白','narration':'旁白'}[row['kind']] if zh else row['kind']
            cue+=f"\n{row['start']:g}–{row['end']:g}s  {label}  {row['speaker']}  «{row['text']}»"
    else:
        cue+=('不说话。' if zh else 'No speech.')
    result=dict(shot)
    for field,silent in [('prompt','静音，不生成音乐。' if zh else 'Silent video without music.'),
                         ('compact','全片同画风，静音。' if zh else 'Same style. Silent.')]:
        text=shot.get(field)
        if not text: continue
        before,sep,after=text.rpartition('\n'+silent)
        result[field]=(before+after if sep else text)+'\n'+cue
    return result


def build(key,shot,*,first=None,reference=None,characters=None,live=False,native_audio=False):
    """Return POST URL and body. The default redacts every media value and never connects."""
    if key not in ROUTES: raise ValueError("Unknown video provider")
    if native_audio and key not in NATIVE_AUDIO:
        raise ValueError('Native audio is not configured for this route. Dub the final edit separately.')
    if 'native_audio' in shot and shot['native_audio'] is not native_audio:
        raise ValueError('Match the prepared --native-audio setting. Rebuild the plan to switch modes.')
    characters=characters or []
    route=ROUTES[key]
    durations=required_seconds(key,bool(characters),bool(reference))
    model=route.model
    url=endpoint(key,live)
    duration=shot.get('duration')
    if type(duration) not in (int,float) or duration not in durations:
        raise ValueError(f"{key} with these inputs supports whole seconds: "+', '.join(map(str,durations)))
    duration=int(duration)
    ratio=shot.get('ratio')
    if ratio not in route.ratios: raise ValueError(f"{key} supports "+', '.join(route.ratios))
    if native_audio: shot=_native(shot)
    prompt=shot.get('prompt','')
    avoid=shot.get('avoid',shot.get('avoid_zh',''))
    if not isinstance(prompt,str) or not prompt.strip(): raise ValueError('Missing video prompt')
    note,images=image_refs(key,shot,first,reference,characters,live)
    head=note+'\n' if note else ''
    limit=5000 if key=='vidu-turbo' and images else route.limit
    if limit and len(head+prompt)>limit and shot.get('compact'):
        prompt=shot['compact']
    prompt=head+prompt
    if limit and len(prompt)>limit:
        raise ValueError(f"Prompt exceeds {limit} characters. Shorten the shot without dropping the style lock.")
    image=images[0] if images else None
    role='first_frame' if first else 'reference_image'
    if route.submit=='ali':
        inputs={'prompt':prompt}
        params={'duration':duration,'ratio':ratio,'resolution':'720P'}
        if images: inputs['media']=[{'type':role,'url':photo} for photo in images]
        if key.startswith('happywan'):
            params.update(reference_task_type='reference' if (reference or characters) else 'auto',audio=native_audio)
            if first: params['ratio']='adaptive'
        elif key.startswith('kling'):
            params={'duration':duration,'mode':'std'}
            if not first: params['aspect_ratio']=ratio
            if key=='kling-cn': params['audio']=False
        elif key=='wan':
            params['prompt_extend']=False
            if avoid: inputs['negative_prompt']=avoid
        payload={'model':model,'input':inputs,'parameters':params}
    elif key in ('kling-omni','kling-4-omni'):
        settings={'resolution':'720p','duration':duration}
        if key=='kling-omni':settings.update(audio='off',multi_shot=False)
        if not first:settings['aspect_ratio']=ratio
        contents=[{'type':'prompt','text':prompt}]
        for n,photo in enumerate(images,1):
            if photo.startswith('data:'):photo=photo.split(',',1)[1]
            contents.append({'type':'first_frame' if first else 'refer_image','url':photo,'id':f'image_{n}'})
        payload=dict(contents=contents,settings=settings)
    elif key=='kling':
        settings={'resolution':'720p','duration':duration,'audio':'off','multi_shot':False}
        if image:
            url=KBASE+'/image-to-video/'+model
            if image.startswith('data:'): image=image.split(',',1)[1]
            payload={'contents':[{'type':'prompt','text':prompt},{'type':'first_frame','url':image}],'settings':settings}
        else:
            settings['aspect_ratio']=ratio
            payload={'prompt':prompt,'settings':settings}
    elif key.startswith('seedance') or key.startswith('minimax'):
        content=[{'type':'text','text':prompt}]
        for photo in images: content.append({'type':'image_url','image_url':{'url':photo},'role':role})
        payload={'model':model,'content':content,'ratio':ratio,'duration':duration,
                 'resolution':'768P' if key.startswith('minimax') else '720p','generate_audio':native_audio}
    elif key.startswith('vidu'):
        payload=dict(model=model,prompt=prompt,duration=duration,aspect_ratio=ratio,resolution='720p',audio=False)
        if images:
            url=VIDU+'/reference2video'
            payload.update(images=images)
    elif key.startswith('pixverse'):
        payload=dict(model=model,prompt=prompt,duration=duration,aspect_ratio=ratio,quality='720p',generate_audio_switch=False)
    elif key=='hunyuan':
        payload=dict(model=model,prompt=prompt,duration=duration,resolution='720p')
        if avoid: payload['negative_prompt']=avoid
        if image: payload['image' if image.startswith('data:') else 'image_url']=image
        else: payload['aspect_ratio']=ratio
    elif key=='cogvideo':
        payload=dict(model=model,prompt=prompt,duration=duration,quality='quality',with_audio=False,
                     size='1024x1024' if ratio=='1:1' else DIM[ratio])
        if image: payload['image_url']=image
    elif key=='runway':
        payload=dict(model=model,promptText=prompt,ratio=DIM[ratio].replace('x',':'),duration=duration)
        if image:
            url=RUNWAY+'/image_to_video'
            payload['promptImage']=image
    elif key=='veo':
        instance={'prompt':prompt}
        if image:
            blob={'mimeType':image.split(';')[0][5:],'bytesBase64Encoded':image.split(',',1)[1]}
            if first:instance['image']=blob
            else:instance['referenceImages']=[dict(image=blob,referenceType='asset')]
        params=dict(sampleCount=1,durationSeconds=duration,aspectRatio=ratio,resolution='720p',generateAudio=False)
        if avoid: params['negativePrompt']=avoid
        payload={'instances':[instance],'parameters':params}
    elif key=='gemini-omni':
        content=prompt
        if images:
            content=[dict(type='image',mime_type=v.split(';')[0][5:],data=v.split(',',1)[1]) for v in images]
            content.append(dict(type='text',text=prompt))
        payload=dict(model=model,input=content,response_format=dict(type='video',aspect_ratio=ratio,
                     duration=f'{duration}s',resolution='720p'))
    elif key=='grok':
        payload=dict(model=model,prompt=prompt,duration=duration,aspect_ratio=ratio,resolution='720p',generate_audio=False)
    elif key=='pika':
        payload=dict(prompt=prompt,duration_s=duration,aspect_ratio=ratio,resolution='720p')
        if avoid: payload['negative_prompt']=avoid
    elif key=='luma':
        payload=dict(model=model,type='video',prompt=prompt,aspect_ratio=ratio,
                     video=dict(resolution='720p',duration=f'{duration}s'))
    elif key=='ltx':
        payload=dict(model=model,prompt=prompt,duration=duration,resolution=DIM[ratio],generate_audio=False)
    elif key=='fal-kling':
        payload=dict(prompt=prompt,duration=str(duration),aspect_ratio=ratio,generate_audio=False)
        if avoid: payload['negative_prompt']=avoid
    elif key=='replicate-hailuo':
        inputs=dict(prompt=prompt,duration=duration,resolution='768p',prompt_optimizer=False)
        if image: inputs['first_frame_image']=image
        payload={'input':inputs}
    else: raise ValueError("Missing adapter")
    return url,payload
