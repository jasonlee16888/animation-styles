"""Optional external writing models. Save drafts for review. Never evaluate generated source."""
import ast
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit
from cloud import request, secret, path
from providers import ALI_PATH, endpoint
from direction import film

# Type, base URL and the only credential the adapter is allowed to read.
WRITERS={
 'openai':('responses','https://api.openai.com/v1','OPENAI_API_KEY'),
 'claude':('messages','https://api.anthropic.com/v1','ANTHROPIC_API_KEY'),
 'gemini':('google','https://generativelanguage.googleapis.com/v1beta','GEMINI_API_KEY'),
 'deepseek':('chat','https://api.deepseek.com','DEEPSEEK_API_KEY'),
 'qwen':('chat','ali','DASHSCOPE_API_KEY'),
 'glm':('chat','https://open.bigmodel.cn/api/paas/v4','ZHIPU_API_KEY'),
 'kimi':('chat','https://api.moonshot.cn/v1','MOONSHOT_API_KEY'),
 'doubao':('chat','https://ark.cn-beijing.volces.com/api/v3','ARK_API_KEY'),
 'minimax':('chat','https://api.minimax.io/v1','MINIMAX_API_KEY'),
 'mistral':('chat','https://api.mistral.ai/v1','MISTRAL_API_KEY'),
 'grok':('responses','https://api.x.ai/v1','XAI_API_KEY'),
 'openrouter':('chat','https://openrouter.ai/api/v1','OPENROUTER_API_KEY'),
 'siliconflow':('chat','https://api.siliconflow.cn/v1','SILICONFLOW_API_KEY'),
 'ollama':('chat','http://127.0.0.1:11434/v1',None),
 'lmstudio':('chat','http://127.0.0.1:1234/v1',None),
 'compatible':('chat','custom','STUDIO_CHAT_KEY')
}


def payload(provider,model,brief,live=False):
    protocol,base,key=WRITERS[provider]
    if not re.fullmatch(r'[A-Za-z0-9][a-zA-Z0-9_:/.-]{0,159}',model) or '..' in model:
        raise ValueError("Supply an explicit model ID from the account")
    if base=='ali': base=endpoint('happywan',live)[:-len(ALI_PATH)]+'/compatible-mode/v1'
    if base=='custom':
        base=os.getenv('STUDIO_CHAT_BASE','').rstrip('/')
        parsed=urlsplit(base)
        if (not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment or
            not (parsed.scheme=='https' or (parsed.scheme=='http' and parsed.hostname in ('127.0.0.1','localhost','::1')))):
            raise ValueError("Set STUDIO_CHAT_BASE to your trusted HTTPS API base or HTTP loopback including /v1")
        if parsed.hostname in ('127.0.0.1','localhost','::1'): key=None
    headers={}
    if live and key:
        token=secret(key)
        if protocol=='messages': headers={'x-api-key':token,'anthropic-version':'2023-06-01'}
        elif protocol=='google': headers={'x-goog-api-key':token}
        else: headers={'Authorization':'Bearer '+token}
    messages=[{'role':'user','content':brief}]
    if protocol=='google':
        if '/' in model or ':' in model: raise ValueError('Use a Gemini model name without a prefix')
        return base+'/models/'+model+':generateContent',headers,{'contents':[{'role':'user','parts':[{'text':brief}]}]}
    if protocol=='responses':
        return base+'/responses',headers,{'model':model,'input':brief,'store':False}
    if protocol=='messages':
        return base+'/messages',headers,{'model':model,'messages':messages,'max_tokens':8192}
    return base+'/chat/completions',headers,{'model':model,'messages':messages,'stream':False}


def read_text(provider,result):
    protocol=WRITERS[provider][0]
    if protocol=='google':
        blocks=path(result,'candidates',0,'content','parts') or []
        text=''.join(p['text'] for p in blocks if 'text' in p and not p.get('thought'))
    elif protocol=='responses':
        text=''.join(p['text'] for row in result.get('output',[]) if row.get('type')=='message'
                     for p in row.get('content',[]) if p.get('type')=='output_text')
    elif protocol=='messages':
        text=''.join(p['text'] for p in result.get('content',[]) if p.get('type')=='text')
    else: text=path(result,'choices',0,'message','content')
    if not isinstance(text,str) or not text.strip(): raise ValueError("Writer returned no usable draft")
    text=re.sub(r'^\s*<think>.*?</think>\s*','',text,flags=re.S).strip()
    match=re.fullmatch(r'\x60{3}(?:python|json|py)?\s*\n(.*)\n\x60{3}',text,re.S)
    return (match.group(1) if match else text).strip()+'\n'


def check_draft(text,mode,original):
    if mode=='python':
        tree=ast.parse(text)
        if not any(isinstance(node,ast.FunctionDef) and node.name=='draw' for node in tree.body):
            raise ValueError("Expected draw(stage,t) in Python draft")
        # A syntax check cannot establish trust. Leave the source as a non-executable text draft.
        return text
    data=json.loads(text)
    if not isinstance(data,dict) or data.get('style')!=original['style'] or data.get('ratio')!=original['ratio']:
        raise ValueError("Writer changed the global style or ratio")
    if mode=='film':
        if data.get('language')!=original.get('language','zh'): raise ValueError("Writer changed the film language")
        # A visual rewrite must not invent voices or move a line across an edit.
        if 'characters' in original: data['characters']=original['characters']
        elif isinstance(data.get('characters'),list):
            for member in data['characters']:
                if isinstance(member,dict): member.pop('voice',None)
        for field in ('narrator','subtitles'):
            if field in original: data[field]=original[field]
            else: data.pop(field,None)
        timed=any(s.get('dialogue') for s in original['shots'])
        if timed and (not isinstance(data.get('shots'),list) or len(data['shots'])!=len(original['shots'])):
            raise ValueError('Keep the original shot boundaries for dialogue')
        for i,s in enumerate(data.get('shots',[])):
            if not isinstance(s,dict): raise ValueError('Invalid shot in draft')
            s.pop('dialogue',None)
            if timed:
                old=original['shots'][i]
                if s.get('seconds')!=old['seconds']: raise ValueError('Writer moved a dialogue cut')
                for field in ('dialogue','narration','caption'):
                    if field in old:s[field]=old[field]
        film(data)
        for k in ('anchor','treatment','negative'):
            v=original.get(k,'')
            if v and v not in data.get(k,''): data[k]=v+'\n'+data.get(k,'')
    elif mode=='story':
        from story import validate
        if data.get('allow_style_changes'): raise ValueError("Style changes are disabled")
        validate(data)
    else: raise ValueError('Pick film, story or python when calling an external writer')
    if abs(sum(i['seconds'] for i in original['shots'])-sum(i['seconds'] for i in data['shots']))>.001:
        raise ValueError("Writer changed the film duration")
    return json.dumps(data,ensure_ascii=False,indent=2)+'\n'


def draft(provider,model,brief,mode,data,dest):
    dest=Path(dest)
    if dest.suffix.lower()!=('.txt' if mode=='python' else '.json'):
        raise ValueError("Save Python drafts to .txt and scene drafts to .json")
    if os.path.lexists(dest): raise FileExistsError(dest)
    dest.parent.mkdir(parents=True,exist_ok=True)
    url,headers,body=payload(provider,model,brief,True)
    response=request(url,headers,body,240)
    text=check_draft(read_text(provider,response),mode,data)
    with dest.open('x',encoding='utf-8') as f: f.write(text)
    return dest
