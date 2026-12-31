"""Transports for a single authorized speech take. No implicit retries or alternate voices."""
import base64
from functools import lru_cache
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import build_opener, Request, ProxyHandler
import uuid
import wave

from media import check_url, MediaRedirect, NoRedirect, Problem
from voices import ROUTES, request_spec

MAX_BYTES = 32*1024**2
TIMEOUT = 120


def _setting(name):
    value = os.environ.get(name, '').strip()
    if not value or len(value)>8192 or not value.isascii() or not value.isprintable() or any(c.isspace() for c in value):
        raise Problem('Set '+name+' in the local environment')
    return value


def directory(name):
    value = os.environ.get(name,'')
    if not value and name in ('KOKORO_MODEL_DIR','KOKORO_JA_DIR'):
        from voice_setup import BASE, CN, JA
        pack=CN if name=='KOKORO_MODEL_DIR' else JA
        local=Path(sys.prefix).parent/'models'/pack
        value=local if sys.prefix!=sys.base_prefix and local.is_dir() else BASE/pack
    if not value or not Path(value).is_dir():
        raise Problem('Set '+name+' to the installed model directory')
    return Path(value).resolve()


def _kokoro_path():
    root = directory('KOKORO_MODEL_DIR')
    for name in ('model.onnx','voices.bin','tokens.txt','lexicon-zh.txt','lexicon-us-en.txt','espeak-ng-data'):
        if not (root/name).exists():
            raise Problem('Missing Kokoro 1.1 file or folder: '+name)
    return root


@lru_cache(maxsize=1)
def kokoro_engine(root):
    import sherpa_onnx as so
    lex = ','.join(str(root/f) for f in ('lexicon-zh.txt','lexicon-us-en.txt'))
    k = so.OfflineTtsKokoroModelConfig(model=str(root/'model.onnx'),voices=str(root/'voices.bin'),
                    tokens=str(root/'tokens.txt'),lexicon=lex,
                    data_dir='' if int(so.__version__.split('.')[0])>=2 else str(root/'espeak-ng-data'))
    model = so.OfflineTtsModelConfig(kokoro=k,num_threads=2,provider='cpu')
    rules = ','.join(str(root/f) for f in ('phone-zh.fst','date-zh.fst','number-zh.fst') if (root/f).is_file())
    cfg = so.OfflineTtsConfig(model=model,rule_fsts=rules)
    if not cfg.validate(): raise Problem('Verify the Kokoro 1.1 model directory')
    engine = so.OfflineTts(cfg)
    if engine.num_speakers!=103:
        raise Problem('Use kokoro-multi-lang-v1_1 with its matching 103 voices')
    return engine


def _piper_exe():
    exe = 'piper.exe' if sys.platform=='win32' else 'piper'
    local = Path(sys.executable).parent/exe
    if local.is_file(): return str(local)
    if shutil.which(exe): return shutil.which(exe)
    raise Problem('Install piper-tts and the selected ONNX model first')


def _piper_file(v):
    root = directory('PIPER_MODEL_DIR')
    model = root/(v['model']+'.onnx')
    config = root/(v['model']+'.onnx.json')
    if not model.is_file() or not config.is_file():
        raise Problem('PIPER_MODEL_DIR needs a matching .onnx model and .onnx.json config')
    speakers = json.loads(config.read_text(encoding='utf-8')).get('num_speakers',1)
    if not 0 <= int(v['voice']) < speakers:
        raise Problem('Speaker ID outside the Piper model range')
    return model


def _local_url(name='LOCAL_TTS_PORT',default='8880'):
    port = os.getenv(name,default)
    if not re.fullmatch('[0-9]{1,5}',port) or not 1<=int(port)<=65535:
        raise Problem('Invalid '+name+' for loopback')
    return str(int(port))


def _region(name):
    value = _setting(name)
    if not re.fullmatch('[a-z0-9][a-z0-9-]{0,60}',value):
        raise Problem('Invalid region variable '+name)
    return value


def _aliyun(k):
    ws = _setting('DASHSCOPE_WORKSPACE_ID')
    region = os.getenv('DASHSCOPE_REGION','cn-beijing')
    if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9-]{0,62}',ws):
        raise Problem('Invalid DASHSCOPE_WORKSPACE_ID')
    if region!='cn-beijing' and not (k=='qwen' and region=='ap-southeast-1'):
        raise Problem('Select a supported DASHSCOPE_REGION for '+k)
    return dict(workspace=ws,region=region)


def check_setup(v):
    """Check dependencies and local variable presence before any submission, without contacting providers."""
    k = v['provider']
    if ROUTES[k].mode=='cloud':
        for name in ROUTES[k].needs.split(): _setting(name)
    modules = {'kokoro':'sherpa_onnx', 'openai':'websockets', 'iflytek':'websockets',
               'polly':'boto3', 'tencent':'tencentcloud.tts.v20190823'}
    if k in modules:
        try: available = importlib.util.find_spec(modules[k])
        except ImportError: available = None
        if not available: raise Problem('Install the optional Python dependency for '+k+' (see references/voices.md)')
    if k=='kokoro': _kokoro_path()
    if k=='kokoro-ja':
        for dep in ('kokoro_onnx','misaki','unidic_lite','fugashi','jaconv','mojimoji'):
            if not importlib.util.find_spec(dep):
                raise Problem('Install the Japanese voice dependencies in references/voices.md')
        _ja_path()
    if k=='voicevox': _local_url('VOICEVOX_PORT','50021')
    if k=='piper':
        _piper_exe()
        _piper_file(v)
    if k=='local-openai': _local_url()
    if k=='azure': _region('AZURE_SPEECH_REGION')
    if k=='polly': _region('AWS_REGION')
    if k in ('qwen','cosyvoice'): _aliyun(k)


def wav(pcm,rate):
    if not pcm or len(pcm)%2:
        raise Problem('Incomplete PCM speech response')
    out=io.BytesIO()
    with wave.open(out,'wb') as writer:
        writer.setnchannels(1)
        writer.setsampwidth(2)
        writer.setframerate(rate)
        writer.writeframes(pcm)
    return out.getvalue()


def _ja_path():
    root = directory('KOKORO_JA_DIR')
    for name in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not (root/name).is_file():
            raise Problem('Missing Japanese speech file: '+name)
    return root


@lru_cache(maxsize=1)
def _ja_engine(root):
    from kokoro_onnx import Kokoro
    import unidic_lite
    from misaki.cutlet import Cutlet
    # Fugashi prefers a full UniDic install, even if its dictionary has not been downloaded.
    # Select the bundled offline dictionary during construction only.
    if importlib.util.find_spec('unidic'):
        import unidic
        previous=unidic.DICDIR
        try:
            unidic.DICDIR=unidic_lite.DICDIR
            frontend=Cutlet()
        finally:
            unidic.DICDIR=previous
    else:
        frontend=Cutlet()
    return Kokoro(str(root/'kokoro-v1.0.onnx'),str(root/'voices-v1.0.bin')),frontend


def _japanese(v,text):
    import numpy as np
    engine,frontend=_ja_engine(_ja_path())
    sounds,_=frontend(text)
    if not sounds.strip() or '❓' in sounds: raise Problem('Check Japanese pronunciation or use kana for unfamiliar names')
    y,rate=engine.create(sounds,voice=v['voice'],is_phonemes=True)
    return wav((np.clip(y,-1,1)*32767).round().astype('<i2').tobytes(),rate)


def _voicevox(v,text):
    base='http://127.0.0.1:'+_local_url('VOICEVOX_PORT','50021')
    opener=build_opener(ProxyHandler({}),NoRedirect)
    query=base+'/audio_query?'+urlencode({'speaker':v['voice'],'text':text})
    with opener.open(Request(query,data=b''),timeout=TIMEOUT) as response:
        params=json.loads(_read(response))
    if not isinstance(params,dict) or 'accent_phrases' not in params:
        raise Problem('VOICEVOX did not return a valid accent query')
    url=base+'/synthesis?'+urlencode({'speaker':v['voice']})
    body=json.dumps(params,ensure_ascii=False).encode()
    with opener.open(Request(url,data=body,headers={'Content-Type':'application/json'}),timeout=TIMEOUT) as response:
        return parse('audio',_read(response))


def _local(v,text):
    sid = int(v['voice'])
    if v['provider']=='kokoro':
        import numpy as np
        sound = kokoro_engine(_kokoro_path()).generate(text,sid=sid,speed=1.0)
        pcm = (np.clip(np.asarray(sound.samples),-1,1)*32767).round().astype('<i2')
        return wav(pcm.tobytes(),sound.sample_rate)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)/'take.wav'
        subprocess.run([_piper_exe(),'-m',str(_piper_file(v)),'-s',str(sid),'-f',str(out)],
                       input=(text.replace('\n',' ')+'\n').encode('utf-8'),timeout=TIMEOUT,check=True,
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd=tmp)
        return out.read_bytes()


def b64(value):
    if not isinstance(value,str) or not value:
        raise Problem('Expected audio in the speech response')
    return base64.b64decode(value,validate=True)


def _read(response):
    raw = response.read(MAX_BYTES+1)
    size = response.headers.get('Content-Length')
    if len(raw)>MAX_BYTES or not raw or (size is not None and int(size)!=len(raw)):
        raise Problem('Empty, incomplete or oversized speech response')
    return raw


def _ali_audio(url):
    # A speech download is a fresh, public HTTPS request. Never pass an inference token to storage.
    if not isinstance(url,str) or not url:
        raise Problem('Missing speech download URL')
    check_url(url)
    with build_opener(MediaRedirect).open(url,timeout=TIMEOUT) as response:
        return _read(response)


def _stream(kind,raw):
    # Seed 2 uses consecutive JSON frames. Seed 3 uses newline-delimited events.
    data = raw.decode('utf-8')
    decoder = json.JSONDecoder()
    pos = 0
    chunks = bytearray()
    done = False
    while pos < len(data):
        if data[pos].isspace():
            pos += 1
            continue
        obj,pos = decoder.raw_decode(data,pos)
        if done or not isinstance(obj,dict):
            raise Problem('Unexpected frame in speech stream')
        if kind=='seed2':
            if obj.get('code') not in (0,20000000):
                raise Problem('Seed TTS 2 rejected the line')
            if obj.get('data'): chunks.extend(b64(obj['data']))
            done = obj.get('code')==20000000
        else:
            event = obj.get('event')
            if event=='audio': chunks.extend(b64(obj['audio']))
            elif event=='final': done = obj.get('is_final') is True and obj.get('reason')=='TTS_STREAM_FINAL_REASON_CLOSED'
            elif event not in ('ready','alignment','usage'):
                raise Problem('Unexpected event from Seed TTS 3')
    if not done or not chunks: raise Problem('Incomplete speech stream. Check the service before retrying.')
    return bytes(chunks)


def parse(kind,raw):
    """Convert the provider's full response to encoded audio. A JSON error is never an MP3."""
    if not raw or len(raw)>MAX_BYTES: raise Problem('Invalid response length')
    if kind=='audio':
        if raw.lstrip().startswith((b'{',b'[',b'<')): raise Problem('Provider returned a message instead of audio')
        return raw
    if kind in ('seed2','seed3'): return _stream(kind,raw)
    obj=json.loads(raw)
    if not isinstance(obj,dict) or obj.get('error'): raise Problem('Provider rejected this speech request')
    if kind=='hex':
        if obj.get('base_resp',{}).get('status_code',0)!=0:
            raise Problem('MiniMax rejected the speech request')
        return bytes.fromhex(obj['data']['audio'])
    if kind=='ali':
        result = obj['output']['audio']
        if result.get('url'): return _ali_audio(result['url'])
        decoded=b64(result.get('data'))
        if not decoded.startswith((b'RIFF',b'ID3',b'fLaC',b'OggS',b'\xff')):
            return wav(decoded,24000)
        return decoded
    if kind=='google': return b64(obj.get('audioContent'))
    if kind=='mistral': return b64(obj.get('audio_data'))
    if kind=='gemini':
        if obj.get('status') not in (None,'completed'):
            raise Problem('Gemini TTS did not complete')
        parts = [p for s in obj.get('steps',[]) if s.get('type')=='model_output'
                 for p in s.get('content',[]) if p.get('type')=='audio']
        if not parts: raise Problem('Gemini TTS did not return speech')
        chunk=parts[-1]
        result=b64(chunk['data'])
        if 'pcm' in chunk.get('mime_type','') and not result.startswith(b'RIFF'): return wav(result,24000)
        return result
    raise Problem('Unknown audio response format')



def _http(k,spec):
    url = spec['url']
    local = k=='local-openai'
    headers = dict(spec.get('headers',{}))
    fmt = spec.get('encoding','json')
    if local:
        url = url.format(port=_local_url())
        if os.getenv('LOCAL_TTS_KEY'):
            headers['Authorization'] = 'Bearer '+_setting('LOCAL_TTS_KEY')
    else:
        secret = _setting(ROUTES[k].needs.split()[0])
        if k=='azure':
            url = url.format(region=_region('AZURE_SPEECH_REGION'))
            headers['Ocp-Apim-Subscription-Key']=secret
        elif k=='gemini':
            headers['x-goog-api-key']=secret
        elif k=='elevenlabs':
            headers['xi-api-key']=secret
        elif k.startswith('doubao'):
            headers['X-Api-Key']=secret
            if k=='doubao': headers['X-Api-Request-Id']=str(uuid.uuid4())
        else:
            if k in ('qwen','cosyvoice'): url=url.format(**_aliyun(k))
            if k=='google' and os.getenv('GOOGLE_CLOUD_PROJECT'):
                headers['x-goog-user-project']=_setting('GOOGLE_CLOUD_PROJECT')
            scheme={'inworld':'Basic','deepgram':'Token'}.get(k,'Bearer')
            headers['Authorization']=scheme+' '+secret
    if fmt=='form':
        payload=urlencode(spec['body']).encode()
        headers['Content-Type']='application/x-www-form-urlencoded'
    elif fmt=='ssml':
        payload=spec['body'].encode()
        headers['Content-Type']='application/ssml+xml'
    else:
        payload=json.dumps(spec['body'],ensure_ascii=False).encode()
        headers['Content-Type']='application/json'
    req=Request(url,data=payload)
    for key,value in headers.items(): req.add_unredirected_header(key,value)
    opener=build_opener(ProxyHandler({}),NoRedirect) if local else build_opener(NoRedirect)
    with opener.open(req,timeout=TIMEOUT) as response:
        if response.status!=200: raise Problem('Speech provider did not return a finished take')
        raw=_read(response)
    return parse(spec['result'],raw)


def socket_audio(kind,events):
    """Wait for an explicit successful terminal frame. An early close is not a usable take."""
    samples=bytearray()
    for obj in events:
        if kind=='iflytek':
            if obj.get('code')!=0: raise Problem('iFLYTEK rejected the line')
            part=obj['data']
            if part.get('audio'): samples.extend(b64(part['audio']))
            if part.get('status')==2: return wav(samples,16000)
        elif kind=='realtime':
            event=obj.get('type')
            if event=='error': raise Problem('OpenAI Realtime rejected the line')
            if event=='response.output_audio.delta':
                samples.extend(b64(obj['delta']))
            if event=='response.done':
                if obj.get('response',{}).get('status')!='completed':
                    raise Problem('OpenAI Realtime did not complete')
                return wav(samples,24000)
        if len(samples)>MAX_BYTES: raise Problem('Speech stream too large')
    raise Problem('Speech stream ended before the final event')


def _socket(k,spec):
    from websockets.sync.client import connect
    body=spec['body']
    if k=='iflytek':
        headers={'x-api-key':_setting('XFYUN_API_PASSWORD')}
        body=dict(body,common={'app_id':_setting('XFYUN_APP_ID')})
    else:
        headers={'Authorization':'Bearer '+_setting('OPENAI_API_KEY')}
    with connect(spec['url'],additional_headers=headers,open_timeout=20,close_timeout=3,max_size=MAX_BYTES) as ws:
        until=time.monotonic()+TIMEOUT
        ws.send(json.dumps(body,ensure_ascii=False))
        def stream():
            while time.monotonic()<until:
                yield json.loads(ws.recv(timeout=max(.1,until-time.monotonic())))
        return socket_audio(spec['result'],stream())


def _tencent(body):
    from tencentcloud.common.credential import Credential
    from tencentcloud.common.profile.client_profile import ClientProfile
    from tencentcloud.common.profile.http_profile import HttpProfile
    from tencentcloud.tts.v20190823 import models,tts_client
    cred=Credential(_setting('TENCENTCLOUD_SECRET_ID'),_setting('TENCENTCLOUD_SECRET_KEY'),
                    os.getenv('TENCENTCLOUD_TOKEN'))
    http=HttpProfile()
    http.reqTimeout=TIMEOUT
    http.endpoint='tts.tencentcloudapi.com'
    config=ClientProfile()
    config.httpProfile=http
    client=tts_client.TtsClient(cred,'',config)
    req=models.TextToVoiceRequest()
    session=str(uuid.uuid4())
    req.from_json_string(json.dumps(dict(body,SessionId=session),ensure_ascii=False))
    result=client.TextToVoice(req)
    if result.SessionId and result.SessionId!=session: raise Problem('Tencent session mismatch')
    return b64(result.Audio)


def _polly(body):
    import boto3
    from botocore.config import Config
    config=Config(retries={'total_max_attempts':1},connect_timeout=15,read_timeout=TIMEOUT)
    client=boto3.client('polly',region_name=_region('AWS_REGION'),config=config)
    stream=client.synthesize_speech(**body)['AudioStream']
    try: return stream.read(MAX_BYTES+1)
    finally: stream.close()


def take(v,text,delivery=''):
    """Call one selected service only. Never accept an endpoint from the project."""
    k=v['provider']
    spec=request_spec(v,text,delivery)
    try:
        if k in ('kokoro','piper'): data=_local(v,text)
        elif k=='kokoro-ja': data=_japanese(v,text)
        elif k=='voicevox': data=_voicevox(v,text)
        elif k=='recording': raise Problem('Use --recordings with an approved local take')
        elif k=='polly': data=_polly(spec['body'])
        elif k=='tencent': data=_tencent(spec['body'])
        elif k in ('openai','iflytek'): data=_socket(k,spec)
        else: data=_http(k,spec)
        if not isinstance(data,bytes) or not 32<=len(data)<=MAX_BYTES:
            raise Problem('Empty, truncated or oversized speech')
        return data
    except Problem:
        raise
    except HTTPError as e:
        raise Problem(f'{k} returned HTTP {e.code}. Check the provider before retrying.') from None
    except Exception:
        # SDK exceptions may contain headers, signed URLs, response text or user input.
        raise Problem('Unable to finish the take with '+k+'. Check setup, voice access and job history.') from None
