"""Documented API routes. Capabilities are the intentionally supported subset of each API."""
from dataclasses import dataclass, asdict
from pathlib import Path
import base64
import os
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
    def public(self):
        return {k:v for k,v in asdict(self).items() if k!='submit'}


def span(lo,hi):
    return tuple(range(lo,hi+1))


ROUTES={
    'kling':Route('Kling 3.0 · 可灵','kling-3.0','KLING_API_KEY',KBASE+'/text-to-video/kling-3.0',
        span(3,15),THREE,'https://kling.ai/document-api/api/video/3-0-omni/text-to-video','first',2500),
    'happywan':Route('HappyWan','happywan','DASHSCOPE_API_KEY','ali',
        span(2,45),SIX,ALI_DOC+'happywan-video-generation-api-reference','both',25000),
    'happywan-prime':Route('HappyWan Prime','happywan-prime','DASHSCOPE_API_KEY','ali',
        span(2,45),SIX,ALI_DOC+'happywan-video-generation-api-reference','both',25000),
    'wan':Route('Wan 2.7 · 通义万相','wan2.7-t2v','DASHSCOPE_API_KEY','ali',
        span(2,15),FIVE,ALI_DOC+'text-to-video-api-reference','',1500),
    'happyhorse':Route('HappyHorse 1.1','happyhorse-1.1-t2v','DASHSCOPE_API_KEY','ali',
        span(3,15),SIX,ALI_DOC+'happyhorse-text-to-video-api-reference','',2500),
    'kling-cn':Route('Kling 3.0 · 百炼','kling/kling-v3-video-generation','DASHSCOPE_API_KEY','ali',
        span(3,15),THREE,ALI_DOC+'kling-video-generation-api-reference/','first',2500),
    'kling-v4':Route('Kling 4.0 · 百炼','kling/kling-v4-video-generation','DASHSCOPE_API_KEY','ali',
        span(3,30),THREE+('21:9',),ALI_DOC+'kling-video-generation-api-reference/','first',2500),
    'seedance':Route('Seedance 2.6 · 豆包','doubao-seedance-2-6-261215','ARK_API_KEY',ARK,
        span(4,30),SIX,'https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh','both'),
    'seedance-2.5':Route('Seedance 2.5','doubao-seedance-2-5-260628','ARK_API_KEY',ARK,
        span(4,30),SIX,'https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh','both'),
    'minimax':Route('MiniMax H3 · 海螺','MiniMax-H3','MINIMAX_API_KEY',MINIMAX+'/video_generation',
        span(4,15),SIX,'https://platform.minimax.io/docs/api-reference/video-generation-v2-create'),
    'minimax-fast':Route('MiniMax H3 Highspeed','MiniMax-H3-Highspeed','MINIMAX_API_KEY',MINIMAX+'/video_generation',
        span(4,15),SIX,'https://platform.minimax.io/docs/api-reference/video-generation-v2-create'),
    'vidu':Route('Vidu Q3 Pro','viduq3-pro','VIDU_API_KEY',VIDU+'/text2video',
        span(1,16),FIVE,'https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video','',20000),
    'vidu-turbo':Route('Vidu Q3 Turbo','viduq3-turbo','VIDU_API_KEY',VIDU+'/text2video',
        span(1,16),FIVE,'https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video','',20000),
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
        (4,6,8),PAIR,'https://docs.cloud.google.com/gemini/platform/models/video/generate-videos-from-an-image','local'),
    'gemini-omni':Route('Gemini Omni Flash','gemini-omni-1.2-flash','GEMINI_API_KEY','https://generativelanguage.googleapis.com/v1beta/interactions',
        span(3,15),PAIR,'https://aistudio.google.com/docs/omni'),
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


def picture(value,mode,preview):
    if not value: return None
    value=str(value)
    if '://' in value:
        u=urlsplit(value)
        if u.scheme!='https' or not u.hostname or u.username or u.password or any(c.isspace() for c in value):
            raise ValueError('Use an HTTPS image URL with no credentials, or a local PNG/JPEG')
        if mode=='local': raise ValueError('This route requires a local image')
        return '<https image URL>' if preview else value
    if mode=='url': raise ValueError('This route accepts a public HTTPS image URL only')
    path=Path(value)
    if not path.is_file() or not 0<path.stat().st_size<10*1024**2:
        raise ValueError('Choose a local PNG or JPEG under 10 MiB')
    from PIL import Image
    with Image.open(path) as im:
        if im.format not in ('JPEG','PNG') or im.width*im.height>36000000: raise ValueError('Use PNG or JPEG up to 36 MP')
        mime=Image.MIME[im.format]
        im.verify()
    raw='<local image>' if preview else base64.b64encode(path.read_bytes()).decode('ascii')
    return f'data:{mime};base64,'+raw


def build(key,shot,*,first=None,reference=None,live=False):
    """Return POST URL and body. The default redacts every media value and never connects."""
    if key not in ROUTES: raise ValueError("Unknown video provider")
    route=ROUTES[key]
    if first and reference: raise ValueError("Choose a first frame OR an appearance reference")
    if reference and route.media!='both': raise ValueError(f"{key} has no reference route here")
    if first and not route.media: raise ValueError(f"{key} is text-only in this adapter")
    model=route.model
    url=endpoint(key,live)
    duration=shot.get('duration')
    if type(duration) not in (int,float) or duration not in route.durations:
        raise ValueError(f"{key} supports these whole seconds: "+', '.join(map(str,route.durations)))
    duration=int(duration)
    ratio=shot.get('ratio')
    if ratio not in route.ratios: raise ValueError(f"{key} supports "+', '.join(route.ratios))
    prompt=shot.get('prompt','')
    avoid=shot.get('avoid',shot.get('avoid_zh',''))
    if not isinstance(prompt,str) or not prompt.strip(): raise ValueError('Missing video prompt')
    if route.limit and len(prompt)>route.limit and shot.get('compact'):
        prompt=shot['compact']
    if reference:
        note=('只借鉴图1的画风与材质。画面内容和动作以文字故事为准。'
              if shot.get('language')=='zh' else 'Use image 1 for visual style and materials. Follow the written story for content and action.')
        prompt=note+'\n'+prompt
    if route.limit and len(prompt)>route.limit:
        raise ValueError(f"Prompt exceeds {route.limit} characters. Shorten the shot without dropping the style lock.")
    image=picture(reference or first,route.media,not live)
    role='reference_image' if reference else 'first_frame'
    if route.submit=='ali':
        inputs={'prompt':prompt}
        params={'duration':duration,'ratio':ratio,'resolution':'720P'}
        if image: inputs['media']=[{'type':role,'url':image}]
        if key.startswith('happywan'):
            params.update(reference_task_type='reference' if reference else 'auto',audio=False)
            if first: params['ratio']='adaptive'
        elif key.startswith('kling'):
            params={'duration':duration,'mode':'std'}
            if not first: params['aspect_ratio']=ratio
            if key=='kling-cn': params['audio']=False
        elif key=='wan':
            params['prompt_extend']=False
            if avoid: inputs['negative_prompt']=avoid
        payload={'model':model,'input':inputs,'parameters':params}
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
        if image: content.append({'type':'image_url','image_url':{'url':image},'role':role})
        payload={'model':model,'content':content,'ratio':ratio,'duration':duration,
                 'resolution':'768P' if key.startswith('minimax') else '720p','generate_audio':False}
    elif key.startswith('vidu'):
        payload=dict(model=model,prompt=prompt,duration=duration,aspect_ratio=ratio,resolution='720p',audio=False)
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
        if image: instance['image']={'mimeType':image.split(';')[0][5:],'bytesBase64Encoded':image.split(',')[1]}
        params=dict(sampleCount=1,durationSeconds=duration,aspectRatio=ratio,resolution='720p',generateAudio=False)
        if avoid: params['negativePrompt']=avoid
        payload={'instances':[instance],'parameters':params}
    elif key=='gemini-omni':
        payload=dict(model=model,input=prompt,response_format=dict(type='video',aspect_ratio=ratio,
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
