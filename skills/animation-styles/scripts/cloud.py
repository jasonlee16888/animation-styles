"""One explicit paid submission at a time. Resume by ID. Never forward credentials to a CDN."""
import base64
import binascii
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener

from media import Problem, NoRedirect, check_mp4, download
from providers import (ROUTES, endpoint, build, KBASE, VIDU, TENCENT, ZHIPU, PIX, PIKA, XAI,
                       MINIMAX, RUNWAY, FAL, REPLICATE, ALI_PATH)

PENDING={'created','pending','running','queued','submitted','processing','queueing','starting',
         'in_progress','in_queue','throttled','preparing','waiting','generating','executing','polling','5'}
SUCCESS={'succeeded','success','completed','done','succeed','1'}
FAILED={'failed','fail','canceled','cancelled','expired','rejected','error','aborted','7','8','unknown'}


def request(url,headers,body=None,timeout=60,large=False):
    data=json.dumps(body,ensure_ascii=False).encode('utf-8') if body is not None else None
    req=Request(url,data=data,headers={'Content-Type':'application/json','Accept':'application/json'})
    for k,v in headers.items(): req.add_unredirected_header(k,v)
    limit=384*1024**2 if large else 8*1024**2
    try:
        with build_opener(NoRedirect).open(req,timeout=timeout) as resp:
            raw=resp.read(limit+1)
        if len(raw)>limit: raise Problem("Provider response exceeded the size limit")
        obj=json.loads(raw)
    except HTTPError as e:
        raise Problem(f"Provider HTTP {e.code}. Check authorization, quota and the task dashboard before retrying.") from None
    except (ValueError,HTTPException,OSError):
        raise Problem("Network or response error. Check the provider dashboard before a new submission.") from None
    if not isinstance(obj,dict) or obj.get('error') or obj.get('type')=='error':
        raise Problem("The provider returned an error. Check the task dashboard.")
    return obj


def secret(name):
    token=os.getenv(name,'').strip()
    if not token or not token.isascii() or not token.isprintable() or any(c.isspace() for c in token):
        raise Problem("Set "+name+" in your local environment.")
    return token


def headers(key,submit=False):
    route=ROUTES[key]
    token=secret(route.key)
    if key.startswith('pixverse'): return {'API-KEY':token,'Ai-trace-id':str(uuid.uuid4())}
    if key=='pika': return {'X-API-Key':token}
    if key=='gemini-omni': return {'x-goog-api-key':token}
    kind='Key' if key=='fal-kling' else ('Token' if key.startswith('vidu') else 'Bearer')
    fields={'Authorization':kind+' '+token}
    if key=='runway': fields['X-Runway-Version']='2024-11-06'
    if submit and route.submit=='ali': fields['X-DashScope-Async']='enable'
    return fields


def path(obj,*steps):
    for part in steps:
        if type(part) is int and isinstance(obj,list) and len(obj)>part:
            obj=obj[part]
        elif isinstance(obj,dict): obj=obj.get(part)
        else: return None
    return obj


def check_id(key,task):
    if type(task) is int: task=str(task)
    if not isinstance(task,str): raise Problem("Task ID missing. Check your provider dashboard before retrying.")
    if key=='veo':
        if not re.fullmatch(r'projects/[A-Za-z0-9-]+/locations/us-central1/publishers/google/models/[a-z0-9.-]+/operations/[a-zA-Z0-9_-]+',task):
            raise Problem('Invalid Vertex operation name')
        if '/models/'+ROUTES[key].model+'/' not in task: raise Problem('Vertex model mismatch')
    elif not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9._:-]{0,255}',task):
        raise Problem("Invalid task ID")
    return task


def common(key,obj):
    if not isinstance(obj,dict): raise Problem('Expected an API object')
    if key in ('kling','kling-omni','kling-4-omni') and obj.get('code',0) not in (0,'0'): raise Problem('Kling rejected this operation')
    if key.startswith('pixverse') and obj.get('ErrCode',0) not in (0,'0'): raise Problem('PixVerse rejected this operation')
    if obj.get('error') or obj.get('type')=='error': raise Problem('Provider returned an error')


def identity(key,obj):
    common(key,obj)
    if ROUTES[key].submit=='ali': result=path(obj,'output','task_id')
    elif key in ('kling','kling-omni','kling-4-omni'): result=path(obj,'data','id')
    elif key.startswith('pixverse'): result=path(obj,'Resp','video_id')
    elif key in ('fal-kling','grok'): result=obj.get('request_id')
    elif key=='veo': result=obj.get('name')
    elif key=='gemini-omni' and obj.get('status')=='completed': return None
    elif key.startswith(('vidu','minimax')) or key=='hunyuan': result=obj.get('task_id')
    else: result=obj.get('id')
    return check_id(key,result)


def query(key,task):
    task=check_id(key,task)
    base=endpoint(key,True)
    if ROUTES[key].submit=='ali': return base[:-len(ALI_PATH)]+'/api/v1/tasks/'+task,None
    if key in ('kling','kling-omni','kling-4-omni'): return KBASE+'/tasks?task_ids='+task,None
    if key.startswith('minimax'): return MINIMAX+'/query/video_generation/'+task,None
    if key.startswith('vidu'): return VIDU+'/tasks/'+task+'/creations',None
    if key.startswith('pixverse'): return PIX+'/result/'+task,None
    if key=='hunyuan': return TENCENT+'/tasks/'+task,None
    if key=='cogvideo': return ZHIPU+'/async-result/'+task,None
    if key=='runway': return RUNWAY+'/tasks/'+task,None
    if key=='pika': return PIKA+'/jobs/'+task,None
    if key=='veo': return base.split(':predictLongRunning')[0]+':fetchPredictOperation',{'operationName':task}
    if key=='grok': return XAI+'/'+task,None
    if key=='fal-kling': return FAL+'/fal-ai/kling-video/requests/'+task+'/status',None
    if key=='replicate-hailuo': return REPLICATE+'/predictions/'+task,None
    return base+'/'+task,None


def evaluate(key,obj,task):
    common(key,obj)
    record=obj
    status=obj.get('status','')
    media=None
    inline=False
    known=None
    if ROUTES[key].submit=='ali':
        record=obj.get('output',{})
        status=path(record,'task_status')
        known=path(record,'task_id')
        media=path(record,'video_url') or path(record,'results',0,'url')
    elif key in ('kling','kling-omni','kling-4-omni'):
        record=path(obj,'data',0)
        known=path(record,'id')
        status=path(record,'status')
        media=next((v.get('url') for v in (path(record,'outputs') or []) if isinstance(v,dict) and v.get('type','video')=='video'),None)
    elif key.startswith('seedance'):
        known=obj.get('id')
        media=path(obj,'content','video_url')
    elif key.startswith('minimax'):
        record=obj.get('task',obj)
        status=path(record,'status')
        known=path(record,'id')
        media=path(record,'content','url')
    elif key.startswith('vidu'):
        status=obj.get('state')
        known=obj.get('task_id')
        media=path(obj,'creations',0,'url')
    elif key.startswith('pixverse'):
        status=path(obj,'Resp','status')
        known=path(obj,'Resp','video_id')
        media=path(obj,'Resp','url')
    elif key=='hunyuan':
        known=obj.get('task_id')
        media=path(obj,'videos',0,'url')
    elif key=='cogvideo':
        known=obj.get('id')
        status=obj.get('task_status')
        media=path(obj,'video_result',0,'url')
    elif key=='grok':
        media=path(obj,'video','url')
    elif key in ('luma','runway','replicate-hailuo','pika','ltx'):
        known=obj.get('id')
        if key=='pika': media=path(obj,'output','video','url') or path(obj,'output','url') or obj.get('output')
        elif key=='luma':
            status=obj.get('state')
            media=path(obj,'output',0,'url')
        elif key=='runway': media=path(obj,'output',0)
        elif key=='ltx': media=path(obj,'result','video_url')
        else: media=path(obj,'output',0) if isinstance(obj.get('output'),list) else obj.get('output')
    elif key=='veo':
        if not obj.get('done'): return None
        known=obj.get('name')
        media=path(obj,'response','videos',0,'bytesBase64Encoded')
        status='done'
        inline=True
    elif key=='gemini-omni':
        known=obj.get('id')
        for step in obj.get('steps',[]):
            if not isinstance(step,dict) or step.get('type')!='model_output': continue
            for item in step.get('content',[]):
                if isinstance(item,dict) and item.get('type')=='video':
                    media=item.get('data')
                    inline=True
        if media: status='done'
    elif key=='fal-kling':
        known=obj.get('request_id')
        if known is not None and task and str(known)!=str(task):raise Problem('Task ID mismatch')
        if str(status).lower()=='completed' and not path(obj,'video','url'): return ('fal',None)
        if path(obj,'video','url'):
            status='done'
            media=path(obj,'video','url')
    if task and known is not None and str(known)!=str(task):
        raise Problem('The returned task ID does not match the requested task')
    state=str(status).lower()
    if state in FAILED: raise Problem("Provider task failed, was canceled or expired. Review its status before retrying.")
    if state in PENDING: return None
    if state not in SUCCESS: raise Problem("Unrecognized provider state. Check the task before retrying.")
    if not isinstance(media,str) or not media:
        raise Problem("Completed task has no downloadable video. Check moderation and the provider console.")
    return ('base64' if inline else 'url',media)


def receive(key,task,until):
    while time.monotonic()<until:
        url,body=query(key,task)
        data=request(url,headers(key),body,max(.1,min(120,until-time.monotonic())),key in ('veo','gemini-omni'))
        result=evaluate(key,data,task)
        if result and result[0]=='fal':
            done=request(url[:-len('/status')],headers(key))
            result=evaluate(key,done,task)
        if result: return result
        time.sleep(min(6,max(0,until-time.monotonic())))
    raise Problem("Timed out. The provider may still be running. Use --resume with the saved ID.")


def write_media(result,dest):
    with dest.open('w+b') as f:
        if result[0]=='url':
            download(result[1],f)
        elif result[0]=='base64':
            try: f.write(base64.b64decode(result[1],validate=True))
            except (ValueError,binascii.Error): raise Problem("Invalid inline video") from None
            check_mp4(f)
        else: raise Problem("Expected a downloadable clip")
    return dest


def generate(key,out,*,shot=None,first=None,reference=None,characters=None,task=None,timeout=1200,native_audio=False):
    from movie import new_path,ffmpeg,probe
    from providers import NATIVE_AUDIO
    if native_audio and key not in NATIVE_AUDIO: raise ValueError('Unsupported native audio route')
    path_out=new_path(out)
    if not 1<=timeout<=86400: raise ValueError('Use --timeout 1..86400')
    if task is not None and (shot or first or reference or characters): raise ValueError('Resume takes an ID only')
    if not shutil.which('ffprobe'): raise ValueError('Install ffprobe before making a paid request')
    remux=ffmpeg()
    with tempfile.TemporaryDirectory(dir=path_out.parent) as work:
        raw=Path(work)/'provider.mp4'
        target=Path(work)/'final.mp4'
        result=None
        if task is None:
            url,body=build(key,shot,first=first,reference=reference,characters=characters,live=True,native_audio=native_audio)
            auth=headers(key,True)
            print("Submitting one external generation to",ROUTES[key].name,file=sys.stderr,flush=True)
            data=request(url,auth,body,timeout=min(timeout,600 if key=='gemini-omni' else 90),large=key=='gemini-omni')
            if key=='gemini-omni' and data.get('steps'):
                result=evaluate(key,data,None)
            if not result: task=identity(key,data)
        if task is not None:
            check_id(key,task)
            print(f"RESUME  --provider {key} --resume {task}"+(" --native-audio" if native_audio else ""),file=sys.stderr,flush=True)
        if not result:
            if not task: raise Problem('Missing job ID. Check provider dashboard.')
            result=receive(key,task,time.monotonic()+timeout)
        write_media(result,raw)
        # Even when a model always generates sound, keep it only on explicit request.
        sound=['-an']
        if native_audio:
            if not any(s.get('codec_type')=='audio' for s in probe(raw)['streams']):
                raise Problem('Provider result lacks native audio. Check the job before resubmitting.')
            sound=['-map','0:a:0','-c:a','aac','-b:a','192k']
        subprocess.run(remux+['-protocol_whitelist','file,pipe','-i',str(raw),'-map','0:v:0','-map_metadata','-1',
                             *sound,'-sn','-c:v','copy','-movflags','+faststart',str(target)],check=True,stderr=subprocess.PIPE)
        if not any(s.get('codec_type')=='video' for s in probe(target)['streams']):
            raise Problem('No video stream in provider result')
        os.link(target,path_out)
    return path_out
