// Audio previews are pre-rendered. All editing and validation stay on this device.
Object.assign(words,{
 voiceTitle:['角色配音','Voices'],voiceNav:['配音','Voices'],watchDub:['三语样片','Dubbing demo'],dubTitle:['一叶归航 · 对白与旁白','Luna · Dialogue or narration'],editDub:['编辑这版分镜','Edit this dub'],
 target:['声音绑定到','Cast this voice as'],speakerName:['角色名字','Character name'],newSpeaker:['新建角色','New character'],narrator:['旁白','Narrator'],
 vService:['配音方式','Voice provider'],vModel:['模型','Model'],vID:['音色 ID','Voice ID'],vLang:['配音语言','Locale'],
 vSpeed:['语速 ×','Speed ×'],vPitch:['音高 · 半音','Pitch · st'],vGain:['音量 · dB','Gain · dB'],vNotes:['表演提示','Direction'],
 vClear:['解绑音色','Unbind'],vApply:['绑定音色','Assign voice'],vNameError:['请给角色取一个不重复的名字。','Give this character a unique name.'],
 vInvalid:['请检查模型、音色 ID、配音语言和调节范围。','Check model, voice ID, locale and adjustment ranges.'],
 vHelp:['点击试听并选中音色。样音未经变调或变速。','Select a sample to hear the original voice at its default pitch and speed.'],
 localHelp:['本地合成需要安装对应模型。音高和语速会在生成时生效。','Local synthesis requires the selected model. Pitch and speed apply at render time.'],
 cloudHelp:['仅保存设置。请填写有权使用的音色 ID，密钥留在本机。云端合成需另行授权，可能计费。','Settings only. Use an authorized voice ID. Keep keys outside the project. Cloud rendering requires approval and may cost money.'],
 recordedHelp:['按镜头和句序提供录音，例如 001-01.wav。使用有权使用的素材。','Supply an authorized recording for each line, such as 001-01.wav.'],
 vAdd:['选择音色','Choose voice'],vEdit:['编辑台词','Edit dialogue'],addLine:['＋ 台词','＋ Line'],timedLines:['配音台词','Spoken dialogue'],
 linesTip:['起止时间从本镜头开始计算，单位为秒。留空翻译时直接显示原文。','Times are seconds from the start of this shot. Leave translation blank to display the spoken text.'],
 vKind:['声音类型','Speech type'],onscreen:['画内对白','On-screen dialogue'],offscreen:['画外对白','Off-screen dialogue'],thought:['内心独白','Inner voice'],narrationVO:['旁白','Narration'],
 lipOn:['可见的说话人按声音做口型。','Animate the visible speaker’s mouth.'],lipOff:['只配声音，画面中无人跟着念。','Voice only. Keep mouths at rest.'],
 directedLip:['本句有手调口型。换音色、改语速或改台词后会重新估算。','Manually timed mouth poses. Editing speech, speed or voice returns to automatic timing.'],
 vSpeaker:['说话人','Speaker'],vStart:['开始','From'],vEnd:['结束','To'],vText:['台词原文','Spoken text'],vSub:['翻译字幕（可选）','Translated caption (optional)'],
 vTiming:['请按顺序填写台词和时间，确保没有重叠或超出镜头。','Check line text, order, overlaps and shot duration.'],
 vMissing:['请先为说话人绑定音色。','Assign a voice to the speaker first.'],vDelete:['删除台词','Remove line'],vUsed:['这个角色仍有台词，请先更换说话人。','Reassign this speaker’s lines before removing the character.'],
 vFailed:['无法播放这条样音。','Could not play this sample.'],noSlot:['先缩短上一句或延长镜头。','Shorten the preceding line or extend this shot first.'],
 vLocal:['本地','Local'],vCloud:['云端','Cloud'],vRec:['录音','Recording'],vChoose:['选择说话人','Choose speaker'],vAssign:['配音设置','Voices'],
 vDirection:['逐句表演提示（可选）','Delivery note (optional)'],vLines:['句配音','spoken lines']
});
let narrator=null, dubLang='', dubTime=0, dubVersion=0, sampleLang='', voiceSelection=null;
const nr='@narrator', own=(obj,key)=>Object.prototype.hasOwnProperty.call(obj,key);
function localeFor(provider,id,lang=$('plang').value){
 if(provider==='kokoro')return Number(id)>=3?'zh-CN':id==='2'?'en-GB':'en-US';
 if(provider==='kokoro-ja'||provider==='voicevox')return 'ja-JP';
 if(['azure','google'].includes(provider))return id.match(/^[a-z]{2,3}-[A-Z]{2}/)?.[0]||'en-US';
 if(provider==='polly')return ['Takumi','Kazuha'].includes(id)?'ja-JP':id==='Zhiyu'?'cmn-CN':'en-US';
 if(['doubao','doubao-3','glm','iflytek','tencent','baidu','cosyvoice','minimax-cn','siliconflow'].includes(provider))return 'zh-CN';
 if(['deepgram','inworld','mistral','minimax','local-openai'].includes(provider))return 'en-US';
 return lang==='en'?'en-US':'zh-CN'
}
function validVoice(v){
 if(!v||typeof v!=='object'||Array.isArray(v)||Object.keys(v).some(k=>!['provider','voice','model','language','speed','pitch','gain_db','instructions'].includes(k)))throw Error();
 const k=v.provider,id=v.voice;
 if(typeof k!=='string'||!own(data.speech,k)||typeof id!=='string'||id.length>192||!/^[\p{L}\p{N}_][\p{L}\p{N}_.(): /+-]*$/u.test(id)||id.includes('..')||id.includes('://'))throw Error();
 const r=data.speech[k],model=v.model===undefined?r.models[0]:v.model;
 if(typeof model!=='string'||!model||model.length>128||(!r.models.includes(model)&&!(['piper','local-openai'].includes(k)&&/^[\w-][\w.-]*$/.test(model)&&!model.includes('..'))))throw Error();
 if(['kokoro','voicevox','piper','baidu','tencent'].includes(k)&&!/^\d{1,10}$/.test(id))throw Error();
 if(k==='kokoro'&&Number(id)>102||k==='kokoro-ja'&&!r.presets.includes(id))throw Error();
 if((k==='cosyvoice'&&model.startsWith('cosyvoice-v3.5')||k==='doubao'&&model==='seed-icl-2.0')&&r.presets.includes(id))throw Error();
 if(k==='deepgram'&&!/^aura-2-[a-z0-9-]+$/.test(id)||k==='fish'&&!/^[\w-]{1,128}$/.test(id))throw Error();
 if(v.language!==undefined&&(typeof v.language!=='string'||!/^[a-z]{2,3}(-[a-z0-9]{2,8}){0,2}$/i.test(v.language)))throw Error();
 if(v.language&&['kokoro','kokoro-ja','voicevox'].includes(k)&&v.language.split('-')[0]!==localeFor(k,id).split('-')[0])throw Error();
 if(v.language&&['google','azure'].includes(k)&&/^[a-z]{2,3}-[A-Z]{2}-/.test(id)){
  const loc=localeFor(k,id);
  if(![loc,loc.split('-')[0]].includes(v.language)&&!(loc==='cmn-CN'&&['zh','zh-CN'].includes(v.language)))throw Error()
 }
 for(const [key,a,b] of [['speed',.7,1.4],['pitch',-6,6],['gain_db',-18,9]]){
  if(key in v&&(!Number.isFinite(v[key])||v[key]<a||v[key]>b))throw Error()
 }
 if('instructions' in v&&(typeof v.instructions!=='string'||v.instructions.length>300||v.instructions&&!r.notes))throw Error();
 return {...v}
}
function voiceSummary(v){return v?data.speech[v.provider].title+' · '+v.voice:T('vAdd')}
function speakAs(){
 const index=$('voiceTarget').value;
 return index===nr?narrator:actors[index]?.voice
}
function initVoices(){
 $('voiceNav').innerHTML=icon('mic')+'<span>'+T('voiceNav')+'</span>';label($('voiceNav'),T('voiceTitle'));
 for(const id of ['voiceClose','dubClose'])label($(id),T('close'));
 $('vProvider').replaceChildren(...Object.entries(data.speech).map(([k,r])=>
  new Option(T(r.mode==='local'?'vLocal':r.mode==='cloud'?'vCloud':'vRec')+' · '+r.title,k)));
 put('sampleStatus',T('vHelp'));
 label($('voiceTabs'),T('vLang'));label($('dubButtons'),T('vLang'));
 label($('previewVoice'),T('voiceTitle'));label($('dubScreen'),T('dubTitle'))
}
function setProvider(k,v={}){
 const r=data.speech[k],defaultID=r.presets[0],id=v.voice||defaultID;
 $('vProvider').value=k;
 $('modelList').replaceChildren(...r.models.map(x=>new Option(x,x)));
 const ids=k==='kokoro'?data.auditions.filter(a=>a.provider===k).map(a=>a.voice):r.presets;
 $('idList').replaceChildren(...ids.map(x=>new Option(x,x)));
 $('vModel').value=v.model||r.models[0];$('vID').value=id;$('vLang').value=v.language||localeFor(k,id);
 $('vNotesBox').hidden=!r.notes;$('vNotes').value=v.instructions||'';
 put('vMode',T(r.mode+'Help'));put('vError','');
 $('vLang').readOnly=['kokoro','kokoro-ja','voicevox'].includes(k);
 $('vModel').readOnly=r.models.length===1&&!['local-openai','piper'].includes(k);
 highlightSample()
}
function highlightSample(){
 for(const b of all('#sampleList button'))press(b,b.dataset.voice===$('vID').value&&b.dataset.provider===$('vProvider').value)
}
function loadTarget(){
 const v=speakAs()||{}, index=$('voiceTarget').value;
 $('voiceNameRow').hidden=!(index==='new'||index!==nr&&!actors[index]?.name.trim());
 $('voiceName').value='';$('vClear').hidden=!v.provider;
 $('vSpeed').value=v.speed??1;$('vPitch').value=v.pitch??0;$('vGain').value=v.gain_db??0;
 const k=v.provider||'kokoro';
 setProvider(k,v.provider?v:{voice:en?'0':'3'});
 const lang=$('vLang').value.slice(0,2);
 openSamples(['ja','en','zh'].includes(lang)?lang:en?'en':'zh')
}
function openSamples(lang){
 const auditions=data.auditions.filter(a=>a.language.slice(0,2)===lang);
 sampleLang=lang;stopSample();put('voiceQuote','“'+auditions[0].text+'”');
 for(const b of all('#voiceTabs button'))press(b,b.dataset.locale===lang);
 const list=$('sampleList');list.dataset.language=lang;list.replaceChildren();
 for(const a of auditions){
  const btn=document.createElement('button');btn.type='button';btn.dataset.voice=a.voice;btn.dataset.provider=a.provider;
  const id=a.voice,caption=lang==='ja'?id.slice(3).replace(/^./,s=>s.toUpperCase()):
    lang==='en'?['Maple','Sol','Vale'][Number(id)]:
    (Number(id)<58?(en?'Female':'女声'):(en?'Male':'男声'))+' '+String(id).padStart(3,'0');
  btn.innerHTML=icon('play');const el=document.createElement('span');el.textContent=caption;
  const small=document.createElement('small');small.textContent=(lang==='ja'?id:a.language+' · '+id);el.append(small);btn.append(el);
  btn.onclick=()=>{
   setProvider(a.provider,a);
   const player=$('previewVoice');player.pause();player.src=a.src;voiceSelection=a;
   put('sampleStatus',caption+' · '+T('vHelp'));
   player.play().catch(e=>{if(e.name!=='AbortError'&&voiceSelection===a)put('sampleStatus',T('vFailed'))})
  };
  list.append(btn)
 }
 list.scrollTop=0;highlightSample();const match=list.querySelector('[aria-pressed=true]');
 if(match&&match.offsetTop-list.offsetTop>list.clientHeight-45)list.scrollTop=match.offsetTop-list.offsetTop-7
}
function stopSample(){
 const a=$('previewVoice');voiceSelection=null;a.pause();a.removeAttribute('src');a.load();put('sampleStatus',T('vHelp'))
}
function openVoices(index){
 const opts=actors.map((a,i)=>new Option(a.name.trim()||T('newSpeaker')+' '+(i+1),String(i)));
 if(actors.length<3)opts.push(new Option('+ '+T('newSpeaker'),'new'));
 opts.push(new Option(T('narrator'),nr));
 $('voiceTarget').replaceChildren(...opts);
 $('voiceTarget').value=String(index??(actors.length?0:'new'));
 if(!$('details').open)history.replaceState(null,'','#voices');
 if(!$('voiceLab').open)$('voiceLab').showModal();
 loadTarget();$('voiceLab').scrollTop=0
}
$('voiceTarget').onchange=loadTarget;
$('vProvider').onchange=()=>{stopSample();setProvider($('vProvider').value)};
$('vID').oninput=()=>{stopSample();const k=$('vProvider').value;if(['kokoro','kokoro-ja','azure','google','polly'].includes(k))$('vLang').value=localeFor(k,$('vID').value);highlightSample()};
$('voiceNav').onclick=()=>openVoices();
$('voiceClose').onclick=()=>$('voiceLab').close();
$('voiceLab').addEventListener('close',()=>{stopSample();if(location.hash==='#voices')history.replaceState(null,'',location.href.split('#')[0])});
for(const b of all('#voiceTabs button'))b.onclick=()=>openSamples(b.dataset.locale);
function clearPoses(speaker){
 for(const n of notes)for(const line of n.dialogue||[])if(line.speaker===speaker)delete line.visemes
}
function bindVoice(v){
 const target=$('voiceTarget').value;
 if(target===nr)narrator=v;
 else {
  const a=target==='new'?{name:'',traits:''}:actors[target];
  if(!a.name.trim()&&v){
   const name=$('voiceName').value.trim();
   if(!name||name.toLowerCase()===nr||actors.some(m=>m!==a&&m.name.trim().toLowerCase()===name.toLowerCase())){put('vError',T('vNameError'));$('voiceName').focus();return}
   a.name=name
  }
  if(['provider','model','voice','speed','language','instructions'].some(k=>(a.voice?.[k]??'')!==(v?.[k]??'')))clearPoses(a.name.trim());
  if(v)a.voice=v;else delete a.voice;
  if(target==='new'&&v)actors.push(a)
 }
 $('voiceLab').close();refreshCards();
 if(!$('details').open)showStyle(selected?.id||'B03');
 compile();fillNotes();$('members').parentElement.scrollIntoView({block:'nearest'});
 if(v)toast((target===nr?T('narrator'):actors[target==='new'?actors.length-1:target].name)+' · '+voiceSummary(v))
}
$('vClear').onclick=()=>bindVoice(null);
$('vApply').onclick=()=>{
 const v={provider:$('vProvider').value,model:$('vModel').value.trim(),voice:$('vID').value.trim(),language:$('vLang').value.trim(),
 speed:$('vSpeed').valueAsNumber,pitch:$('vPitch').valueAsNumber,gain_db:$('vGain').valueAsNumber};
 if($('vNotes').value.trim())v.instructions=$('vNotes').value.trim();
 try{validVoice(v)}catch{put('vError',T('vInvalid'));return}
 bindVoice(v)
};
function showDub(lang='zh',play=false){
 if($('cinema').open)$('cinema').close();
 if($('voiceLab').open)$('voiceLab').close();
 const screen=$('dubScreen'),item=data.dubbing[lang];
 if(!$('dubCinema').open)$('dubCinema').showModal();
 if(!$('details').open)history.replaceState(null,'','#dub-'+lang);
 if(dubLang!==lang){
  if(screen.readyState>=1&&!screen.seeking)dubTime=screen.ended?0:screen.currentTime;
  dubLang=lang;const seq=++dubVersion;screen.pause();screen.src=item.movie;screen.poster=data.luna.B03.poster;
  screen.onloadedmetadata=()=>{if(seq===dubVersion&&dubTime>0&&dubTime<7.99)screen.currentTime=dubTime};
  screen.preload='auto';screen.load()
 }
 if(play)screen.play().catch(()=>{});
 for(const b of all('#dubButtons button'))press(b,b.dataset.audio===lang);
 const names=item.plan.narrator?T('narrator')+' · '+item.plan.narrator.voice:item.plan.characters.map(a=>a.name+' · '+a.voice.voice).join('  /  ');
 put('dubCredits',(en?'8s · AI voices · Kokoro  /  ':'8 秒 · AI 合成配音 · Kokoro  /  ')+names)
}
$('dubClose').onclick=()=>$('dubCinema').close();
$('dubCinema').addEventListener('close',()=>{$('dubScreen').pause();if(location.hash.startsWith('#dub-'))history.replaceState(null,'',location.href.split('#')[0])});
$('dubLab').onclick=()=>{$('dubCinema').close();openVoices(dubLang==='story'?nr:undefined);openSamples(dubLang==='story'?'zh':dubLang)};
$('watchDub').onclick=$('tryDub').onclick=()=>showDub(dubLang||(en?'en':'zh'),true);
for(const b of all('#dubButtons button'))b.onclick=()=>showDub(b.dataset.audio,!$('dubScreen').paused);
$('dubEdit').onclick=()=>{$('dubCinema').close();importFilm(JSON.parse(JSON.stringify(data.dubbing[dubLang].plan)));openDialogue()};


const kinds=['onscreen','offscreen','thought','narration'];
function kindOf(l){return l.kind??(l.speaker===nr?'narration':'onscreen')}
function rowValid(rows,seconds){
 if(!Array.isArray(rows)||rows.length>40)return false;
 let prev=0;
 for(const row of rows){
  if(!row||typeof row!=='object'||Object.keys(row).some(k=>!['speaker','text','subtitle','delivery','start','end','kind','visemes'].includes(k)))return false;
  for(const [key,limit] of [['speaker',64],['text',600],['subtitle',600],['delivery',300]]){
   if((key in row||key==='speaker'||key==='text')&&(typeof row[key]!=='string'||row[key].length>limit||(['speaker','text'].includes(key)&&!row[key].trim())))return false
  }
  const a='start' in row?row.start:0,b='end' in row?row.end:seconds;
  if(!Number.isFinite(a)||!Number.isFinite(b)||a<prev-1e-8||b>seconds||b-a<.04999)return false;
  if(!kinds.includes(kindOf(row))||('kind' in row&&!row.kind)||(row.speaker===nr)!==(kindOf(row)==='narration'))return false;
  if('visemes' in row){
   if(!Array.isArray(row.visemes)||row.visemes.length>1200||(row.visemes.length&&kindOf(row)!=='onscreen'))return false;
   let at=-1;
   for(const v of row.visemes){
    if(!Array.isArray(v)||v.length!==2||!Number.isFinite(v[0])||v[0]<=at||v[0]<0||v[0]>b-a||!['closed','open','round','teeth','wide','small'].includes(v[1]))return false;
    at=v[0]
   }
  }
  prev=b
 }
 return true
}
function inspectLines(shots,cast,offscreen){
 if(cast.some(a=>a.name.trim().toLowerCase()===nr||a.voice&&!a.name.trim()))return T('vNameError');
 const roster=new Map(cast.map(a=>[a.name.trim(),a.voice]));roster.set(nr,offscreen);
 let i=0;
 for(const shot of shots){
  i++;if(!('dialogue' in shot))continue;
  if(!rowValid(shot.dialogue,shot.seconds))return '#'+i+' · '+T('vTiming');
  for(const l of shot.dialogue){
   const v=roster.get(l.speaker.trim());
   if(!v)return '#'+i+' · '+(l.speaker===nr?T('narrator'):l.speaker)+' · '+T('vMissing');
   if(l.delivery&&!data.speech[v.provider].notes)return '#'+i+' · '+T('vDirection')+' · OpenAI / Gemini'
  }
 }
 return ''
}
function speakerVoice(name){return name===nr?narrator:actors.find(a=>a.name.trim()===name)?.voice}
function changeName(oldName,newName){
 if(!oldName||!newName||oldName===newName||newName.toLowerCase()===nr||actors.some(m=>m.name.trim()===newName))return;
 for(const note of notes)for(const l of note.dialogue||[])if(l.speaker===oldName)l.speaker=newName
}
function openDialogue(){
 $('boards').open=true;
 if(!notes.length){$('story').focus();return}
 $('dialoguePanel').scrollIntoView({block:'center'});$('addLine').focus({preventScroll:true})
}
$('editLines').onclick=openDialogue;$('narratorVoice').onclick=()=>openVoices(nr);
$('lineSettings').onclick=()=>openVoices();
function paintLines(){
 const host=$('dialogueRows'),index=Number($('shotIndex').value),v=notes[index];
 host.replaceChildren();
 put('narratorVoice',T('narrator')+' · '+voiceSummary(narrator));
 if(!v)return;
 const list=actors.map(a=>a.name.trim()).filter(Boolean);
 const total=parseStory()[index]?.seconds||0;
 for(const [i,l] of (v.dialogue||[]).entries()){
  const root=document.createElement('div');root.className='dubline';
  const mode=document.createElement('label'),modeLabel=document.createElement('span'),choice=document.createElement('select');
  modeLabel.textContent=T('vKind');choice.dataset.line='kind';
  for(const k of kinds)choice.add(new Option(T(k==='narration'?'narrationVO':k),k));
  choice.value=kindOf(l);mode.append(modeLabel,choice);root.append(mode);
  const tip=document.createElement('p');tip.className='note';
  const showTip=()=>{tip.textContent=T(kindOf(l)!=='onscreen'?'lipOff':l.visemes?.length?'directedLip':'lipOn')};
  showTip();root.append(tip);
  choice.onchange=()=>{
    l.kind=choice.value;if(l.kind!=='onscreen')delete l.visemes;
    if(l.kind==='narration')l.speaker=nr;else if(l.speaker===nr)l.speaker=list[0]||'';
    compile();paintLines()
  };
  const bar=document.createElement('div');bar.className='dubtiming';root.append(bar);
  function field(parent,k,caption,type,limit=600){
   const label=document.createElement('label'),text=document.createElement('span');text.textContent=T(caption);
   const f=document.createElement(type==='select'?'select':'input');
   if(type==='select'){
    const names=[...new Set([...list,nr,l.speaker].filter(Boolean))];
    f.add(new Option(T('vChoose'),''));for(const name of names)f.add(new Option(name===nr?T('narrator'):name,name))
   }else if(type==='number'){f.type='number';f.step='any';f.min='0';f.max=total}
   else{f.type='text';f.maxLength=limit}
   f.dataset.line=k;f.value=l[k]??(k==='start'?0:k==='end'?total:'');
   f.oninput=()=>{
    if(['delivery','subtitle'].includes(k)&&!f.value.trim())delete l[k];
    else l[k]=type==='number'?f.valueAsNumber:f.value;
    if(k==='speaker'){
      if(l.speaker===nr)l.kind='narration';else if(l.kind==='narration')l.kind='onscreen'
    }
    if(k!=='subtitle'&&k!=='start'&&k!=='end'){delete l.visemes;showTip()}
    compile();
    if(k==='speaker')paintLines()
   };
   label.append(text,f);parent.append(label)
  }
  field(bar,'speaker','vSpeaker','select');field(bar,'start','vStart','number');field(bar,'end','vEnd','number');
  const del=document.createElement('button');label(del,T('vDelete'));del.innerHTML=icon('x');
  del.onclick=()=>{v.dialogue.splice(i,1);if(!v.dialogue.length)delete v.dialogue;paintLines();compile()};bar.append(del);
  field(root,'text','vText','text');field(root,'subtitle','vSub','text');
  if(l.delivery||data.speech[speakerVoice(l.speaker)?.provider]?.notes)field(root,'delivery','vDirection','text',300);
  host.append(root)
 }
 $('addLine').disabled=(v.dialogue?.length||0)>=40
}
$('addLine').onclick=()=>{
 const index=Number($('shotIndex').value),v=notes[index];if(!v)return;
 const total=parseStory()[index].seconds,start=v.dialogue?.at(-1)?.end??0;
 if(total-start<.04999){toast(T('noSlot'));return}
 const speaker=actors.find(a=>a.name.trim()&&a.voice)?.name.trim()|| (narrator?nr:actors.find(a=>a.name.trim())?.name.trim()||nr);
 (v.dialogue??=[]).push({speaker,start,end:total,text:'',kind:speaker===nr?'narration':'onscreen'});
 paintLines();compile();$('dialogueRows').lastElementChild.querySelector('[data-line=text]').focus()
};
function performanceCue(lines,zh){
 const visible=(lines||[]).filter(l=>kindOf(l)==='onscreen');
 if(!visible.length)return lines?.length?(zh?'仅画外声音，画面中的角色不做口型。':'Voice-over only. No visible speech articulation.'):'';
 return (zh?'仅在对应时间让可见的说话人自然开合嘴部。':'Move only the visible speaker’s mouth at these times. ')+visible.map(l=>l.speaker+' '+(l.start??0)+'–'+(l.end??(zh?'镜尾':'cut'))+'s').join(' / ')
}
