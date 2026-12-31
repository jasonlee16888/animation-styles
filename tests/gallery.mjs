// Local UI regression test. Node >=22 and Chrome/Chromium; no package install or network required.
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {mkdtemp, readFile, writeFile, mkdir, rm, readdir} from 'node:fs/promises';
import {join,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {tmpdir} from 'node:os';
import {once} from 'node:events';
import {setTimeout as delay} from 'node:timers/promises';
const app=process.env.CHROME || (process.platform==='darwin'?'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome':'chromium');
const root=fileURLToPath(new URL('..',import.meta.url));
const files=[join(root,'index.html'),join(root,'skills/animation-styles/assets/gallery.html'),...process.argv.slice(2).map(p=>resolve(p))];
const profile=await mkdtemp(join(tmpdir(),'anime-studio-tests-'));
const downloads=join(profile,'exports');
await mkdir(downloads);
const proc=spawn(app,['--headless','--disable-background-networking','--disable-sync','--no-first-run','--disable-default-apps','--no-default-browser-check','--disable-extensions','--disable-component-update','--disable-breakpad','--remote-debugging-pipe','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
const exited=once(proc,'exit');
const waiting=new Map(), errors=[];
let buf='',id=0;
proc.stdio[4].setEncoding('utf8');
proc.stdio[4].on('data',s=>{
 buf+=s;
 while(buf.includes('\0')){
   const n=buf.indexOf('\0'),m=JSON.parse(buf.slice(0,n));buf=buf.slice(n+1);
   if(m.id&&waiting.has(m.id)){waiting.get(m.id)(m);waiting.delete(m.id)}
   if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)
 }
});
function send(method,params={},sessionId){
 return new Promise((res,rej)=>{
  const num=++id;
  const to=setTimeout(()=>rej(Error('Timeout '+method)),15000);
  waiting.set(num,m=>{clearTimeout(to);m.error?rej(Error(m.error.message)):res(m.result)});
  proc.stdio[3].write(JSON.stringify({id:num,method,params,sessionId})+'\0')
 })
}
try {
 const {targetId}=await send('Target.createTarget',{url:'about:blank'});
 const {sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});
 const call=(m,p={})=>send(m,p,sessionId);
 const js=async expression=>{
   const v=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true,userGesture:true});
   if(v.exceptionDetails)throw Error(v.exceptionDetails.exception?.description||v.exceptionDetails.text);
   return v.result.value
 };
 const until=async test=>{for(let i=0;i<180;i++){if(await test())return;await delay(50)}throw Error('Timeout on '+test.toString()+' '+errors.join(','))};
 const screen=async name=>{
  if(!process.env.SHOTS)return;
  await mkdir(process.env.SHOTS,{recursive:true});
  await delay(200);
  const {data}=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
  await writeFile(join(process.env.SHOTS,name+'.png'),Buffer.from(data,'base64'))
 };
 const width=(w,h)=>call('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:w<700});
 await call('Page.enable');await call('Runtime.enable');
 await send('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});
 const checkTiles=async suffix=>{
   const tiles=await js("all('.tile .art img').map(img=>img.getAttribute('src'))");
   assert.deepEqual(tiles,await js("data.styles.map(s=>'docs/assets/tiles/'+s.id+"+JSON.stringify(suffix)+")"));
   assert.equal(new Set(tiles).size,100);
   assert.ok(await js(`Promise.all(all('.tile .art img').map(async img=>{
     img.loading='eager';
     await img.decode();
     return img.naturalWidth>350 && img.naturalWidth<500 && img.naturalHeight>350 &&
            img.clientWidth===img.parentElement.clientWidth && img.clientHeight===img.parentElement.clientHeight
   })).then(ok=>ok.every(Boolean))`))
 };
 for(const [i,file] of files.entries()){
   const url=pathToFileURL(file).href;
   await width(1440,920);
   await call('Page.navigate',{url});
   await until(()=>js("location.href==="+JSON.stringify(url)+" && document.querySelectorAll('.tile').length===100"));
   assert.deepEqual(errors,[]);
   assert.equal(await js("all('.views')[0].children.length"),2);
   if(i===0){
     await checkTiles('.webp');
     await screen('desktop');
     await js("document.querySelector('.tile .art img').dispatchEvent(new Event('error'))");
     assert.ok(await js("document.querySelector('.tile .art img').src.endsWith('/art/A.png')"))
   }
   await js("openFilm(false);$('screen').muted=true;$('screen').preload='auto';$('screen').load()");
   await until(()=>js("$('cinema').open&&$('screen').readyState>=2"));
   assert.equal(await js("Math.abs($('screen').duration-72)<.04&&$('screen').videoWidth===1280&&$('screen').paused&&subtitles.mode==='disabled'"),true);
   await js("$('screen').currentTime=19.74");
   await until(()=>js("!$('screen').seeking&&$('screen').readyState>=2"));
   if(i===0)await screen('movie');
   const atFrame=async (time,length)=>{
     await until(()=>js("$('screen').readyState>=2&&!$('screen').seeking&&Math.abs($('screen').duration-"+length+")<.02&&Math.abs($('screen').currentTime-"+time+")<.035"));
   };
   await js("$('shortFilm').click()");
   await atFrame(1.65,8);
   assert.equal(await js("playingLook==='H01'&&$('screen').loop&&$('tryStyles').hidden===false"),true);
   for(const look of ['B03','H08','H01']){
     await js("document.querySelector('[data-look="+look+"]').click()");
     await atFrame(1.65,8);
     assert.equal(await js("playingLook==='"+look+"'&&$('getFilm').download==='luna-"+look+".mp4'"),true)
   }
   if(i===0)await screen('same-cast');
   await js("$('screen').currentTime=0");
   await atFrame(0,8);
   await js("document.querySelector('[data-look=B03]').click()");
   await atFrame(0,8);
   await js("$('screen').currentTime=4.125");
   await atFrame(4.125,8);
   await js("document.querySelector('[data-look=H08]').click()");
   await atFrame(4.125,8);
   await js("$('useSample').click()");
   assert.equal(await js("film.shots.length===3&&film.style==='H08'&&film.characters[0].name==='小满'&&film.shots[0].seconds===2.5"),true);
   await js("$('restoreProject').click();$('boards').open=false;$('details').close();openFilm(false)");
   await atFrame(19.74,72);
   assert.equal(await js("!$('screen').loop&&$('tryStyles').hidden&&$('getFilm').download==='yesterdays-post.mp4'"),true);
   assert.equal(await js("$('takeLook').click();selected.id==='B03'&&!$('cinema').open&&$('details').open"),true);
   await js("$('details').close()");
   await until(()=>js("location.hash===''"));

   await js("all('.views')[0].lastChild.click()");
   assert.equal(await js("view"),'proofs');
   if(i===0){
     await checkTiles('-proof.webp');
     await screen('proofs')
   }
   if(i<2)assert.equal(await js("Promise.all(Object.values(data.images).map(async url=>{const im=new Image();im.src=url;await im.decode();return im.naturalWidth===1983})).then(r=>r.every(Boolean))"),true);
   if(i===0)assert.equal(await js("data.styles.every(s=>{showStyle(s.id);$('story').value='松枝上的落雪滑落\\n小鸟展翅掠过山谷';compile();const ok=film.style===s.id&&film.shots.length===2&&$('prompt').textContent.includes(s.look)&&$('prompt').textContent.includes(s.code);setRoute('cloud');const v=ok&&$('prompt').textContent.split(s.look).length===3;setRoute('agent');return v})"),true);
   await js("showStyle('H01');$('story').value='一只白鹤穿过清晨的竹林\\n它飞向山谷，沿着水面掠过石桥';$('anchor').value='丹顶，黑色飞羽，脚上有一圈金环';compile()");
   assert.equal(await js("$('detailArt').querySelector('img').naturalWidth===1983 || $('detailArt').querySelector('img').decode().then(()=>true)"),true);
   if(i===0)await screen('composer');
   assert.equal(await js("!!$('details').open&&location.hash==='#H01'"),true);
   await js("const originalStory=$('story').value; $('story').value='[2.5s] 起飞\\n[3秒] 穿过云层\\n[2.5s] 降落';compile();$('boards').open=true;$('shotBeats').value='0–0.5 秒 蓄力\\n0.5–2.5 秒 展翅';$('shotBeats').dispatchEvent(new Event('input'));$('shotHandoff').value='白羽向右';$('shotHandoff').dispatchEvent(new Event('input'))");
   assert.equal(await js("$('schedule').textContent.includes('8s')&&$('prompt').textContent.includes('1920×1080')&&$('prompt').textContent.includes('2.5–5.5s')&&!$('prompt').textContent.includes('0–1.25s')&&$('prompt').textContent.includes('衔接上镜末态，白羽向右')"),true);
   assert.equal(await js("$('cloud').click();$('provider').options.length"),28);
   assert.equal(await js("$('provider').value='kling-omni';compile();$('schedule').textContent.includes('9s')&&$('command').textContent.includes(' prepare ')&&film.shots[0].seconds===2.5"),true);
   await js("$('agent').click();$('details').close();openFilm(false);$('useSample').click()");
   assert.equal(await js("film.shots.length===24&&JSON.stringify(film.shots[0].beats)===JSON.stringify(data.sample.zh.shots[0].beats)&&film.subtitles.length===data.sample.zh.subtitles.length&&$('prompt').textContent.includes('72 秒')"),true);
   await js("$('cloud').click();$('provider').value='happywan';compile()");
   assert.equal(await js("$('schedule').textContent.includes('80s')&&$('command').textContent.includes('prepare --film B03-film.json')"),true);
   if(i===0){
    assert.deepEqual(await js("film"),await js("data.sample.zh"));
    await screen('boards');
   }
   await js("$('restoreProject').click()");
   assert.equal(await js("selected.id==='H01'&&film.shots[0].handoff==='白羽向右'&&film.shots.length===3&&!film.characters&&!film.subtitles"),true);
   await js("notes=[];lastLines=[];$('boards').open=false;$('story').value=originalStory;compile()");
   assert.equal(await js("$('provider').value='veo';compile();$('limit').textContent.length>0"),true);
   assert.equal(await js("$('provider').value='happywan';compile();$('limit').textContent.length===0"),true);
   assert.equal(await js("$('anchor').value===film.anchor&&$('command').textContent.includes('--index 2')"),true);
   assert.equal(await js("$('forth').click();$('story').value.split('\\n').length===2&&selected.id==='H02'"),true);
   await js("$('back').click();$('star').click();$('json').click()");
   if(i>=2){
     await js("$('saveArt').click()");
     await until(async()=>(await readdir(downloads)).includes('H01-proofs.png'));
     const raw=await readFile(join(downloads,'H01-proofs.png'));assert.equal(raw.readUInt32BE(16),391)
   }
   await js("$('close').click();$('saved').click()");
   assert.equal(await js("all('.tile').length"),1);
   await js("$('saved').click();$('lang').click();$('query').value='Layered Papercut';render()");
   assert.equal(await js("all('.tile').length"),1);
   await js("$('query').value='';render()");
   await width(390,844);
   assert.equal(await js("document.documentElement.scrollWidth<=innerWidth"),true);
   if(i===0)await screen('mobile');
   await js("openFilm();$('screen').currentTime=7.35");
   await until(()=>js("!$('screen').seeking&&$('screen').readyState>=2"));
   assert.equal(await js("subtitles.mode==='showing'&&subtitles.cues.length===17&&$('cinema').scrollWidth<=$('cinema').clientWidth"),true);
   if(i===0)await screen('movie-en');
   await js("$('shortFilm').click()");
   await atFrame(4.125,8);
   assert.equal(await js("subtitles.mode==='disabled'&&$('cinema').scrollWidth<=$('cinema').clientWidth"),true);
   if(i===0){await delay(750);await screen('mobile-cast-movie')}
   await js("$('fullFilm').click()");
   await atFrame(7.35,72);
   assert.equal(await js("subtitles.mode==='showing'&&subtitles.cues.length===17"),true);
   await js("$('leave').click()");
   await js("showStyle('D01');$('agent').click();$('story').value='The wind lifts the blue kite.';compile()");
   if(i===0)await screen('phone-details');
   assert.equal(await js("$('details').scrollWidth<=$('details').clientWidth&&$('prompt').textContent.includes(selected.en_look)"),true);
   if(i===0){
     await width(1440,940);
     await js("showStyle('B03');$('addCast').click();$('story').value='Lin Yao opens a letter.';const fields=document.querySelectorAll('.castName,.traits');fields[0].value='Lin Yao';fields[1].value='Plum bob, brass goggles, orange scarf and tan jacket.';for(const el of fields)el.dispatchEvent(new Event('input'));$('cloud').click();$('provider').value='kling-omni';$('stylePhoto').checked=true;compile()");
     const pick=async(selector,path)=>{
       const node=await call('DOM.getDocument');
       const entry=await call('DOM.querySelector',{nodeId:node.root.nodeId,selector});
       await call('DOM.setFileInputFiles',{nodeId:entry.nodeId,files:[path]});
     };
     await pick('#projectFile',join(root,'examples/lilac-orbit/film.en.json'));
     await until(()=>js("film.shots.length===24&&film.language==='en'"));
     assert.deepEqual(await js("film"),await js("data.sample.en"));
     await width(375,844);
     await js("$('boards').open=true;$('boards').scrollIntoView({block:'center'});$('shotIndex').selectedIndex=9;$('shotIndex').dispatchEvent(new Event('change'))");
     assert.equal(await js("$('details').scrollWidth<=$('details').clientWidth&&$('shotHandoff').value===film.shots[9].handoff"),true);
     await screen('phone-boards');
     await width(1440,940);
     await js("$('boards').open=false");
     await js("$('restoreProject').click()");
     assert.equal(await js("actors[0].name==='Lin Yao'&&film.shots.length===1"),true);
     await pick('.imageFile',join(root,'skills/animation-styles/assets/films/yesterdays-post.jpg'));
     await until(()=>js("!!actors[0]?.image"));
     assert.equal(await js("film.characters[0].name==='Lin Yao'&&!JSON.stringify(film).includes('base64')&&$('command').textContent.includes('--cast cast.json --style-ref')&&$('prompt').textContent.includes('@image_2')"),true);
     await js("$('saveCard').click();showStyle('H01')");
     assert.equal(await js("film.style==='H01'&&actors[0].name==='Lin Yao'&&$('prompt').textContent.includes('Lin Yao')&&$('prompt').textContent.includes(selected.en_look)"),true);
     await screen('cast');
     await js("$('provider').value='runway';compile()");
     assert.equal(await js("$('copyCli').disabled&&$('limit').textContent.length>0"),true);
     await js("$('onlyText').click()");
     assert.equal(await js("!$('copyCli').disabled&&!$('command').textContent.includes('--cast')"),true);
     await until(async()=>(await readdir(downloads)).includes('cast.json'));
     await js("document.querySelector('.remove').click()");
     assert.equal(await js("actors.length"),0);
     await pick('#cardFile',join(downloads,'cast.json'));
     await until(()=>js("actors[0]?.name==='Lin Yao'&&!!actors[0].image"));
     await width(390,844);
     await js("$('agent').click();$('members').scrollIntoView({block:'center'})");
     await screen('phone-cast');
     assert.equal(await js("$('details').scrollWidth<=$('details').clientWidth"),true);
     await js("actors=[];refreshCards();compile()");
   }
   await js("$('details').close();stars.clear();localStorage.removeItem('anime-studio.bookmarks')");
   if(i===0){
     // Exercise home page links as fresh navigations, including the selected locale.
     for(const [href,expected] of [
       ['?lang=en#film',"en&&$('cinema').open&&!playingLook&&subtitles.mode==='showing'"],
       ['#luna-B03',"!en&&$('cinema').open&&playingLook==='B03'"],
       ['?lang=en#B03',"en&&$('details').open&&selected.id==='B03'&&film.language==='en'"],
       ['#J10',"!en&&$('details').open&&selected.id==='J10'&&film.language==='zh'"]
     ]){
       await call('Page.navigate',{url:url+href});
       await until(()=>js("location.href==="+JSON.stringify(url+href)+" && document.readyState==='complete' && "+expected))
     }
   }
   await width(1440,900);
   await call('Page.navigate',{url:url+'?lang=zh#voices'});
   await until(()=>js("document.readyState==='complete'&&document.getElementById('voiceLab')?.open&&document.querySelectorAll('#sampleList button').length===100"));
   await js("$('previewVoice').muted=true;all('#sampleList button')[7].click()");
   await until(()=>js("$('previewVoice').readyState>=2&&$('previewVoice').duration>0.5"));
   if(!i)await screen('voices');
   await js("all('#voiceTabs button')[2].click()");
   assert.equal(await js("all('#sampleList button').length"),3);
   await js("all('#voiceTabs button')[1].click();all('#sampleList button')[3].click()");
   assert.equal(await js("all('#sampleList button').length===5&&$('vID').value==='jf_tebukuro'&&$('vLang').value==='ja-JP'"),true);
   await until(()=>js("$('previewVoice').readyState>=2&&$('previewVoice').duration>0.5"));
   await width(390,844);
   if(!i)await screen('mobile-voices');
   assert.ok(await js("$('voiceLab').scrollWidth<=$('voiceLab').clientWidth"));
   await js("$('voiceName').value='小橘';$('vPitch').value=2;$('vApply').click();$('story').value='雨中的猫。';compile();$('editLines').click();$('addLine').click()");
   await js("const spoken=document.querySelector('[data-line=text]');spoken.value='また明日！';spoken.dispatchEvent(new Event('input'));showStyle('H08')");
   assert.ok(await js("film.characters[0].voice.pitch===2&&film.shots[0].dialogue[0].speaker==='小橘'&&film.style==='H08'&&!$('json').disabled"));
   await js("const ren=document.querySelector('.castName');ren.value='柚子';ren.dispatchEvent(new Event('input'));$('narratorVoice').click();$('vProvider').value='azure';$('vProvider').dispatchEvent(new Event('change'));$('vApply').click()");
   assert.ok(await js("film.narrator.provider==='azure'&&film.shots[0].dialogue[0].speaker==='柚子'&&$('command').textContent.includes('dub --film')"));
   await js("const saveVoiced=JSON.stringify(film);importFilm(JSON.parse(saveVoiced));$('cloud').click()");
   assert.deepEqual(await js("film"),await js("JSON.parse(saveVoiced)"));
   assert.ok(await js("!$('prompt').textContent.includes('また明日')&&$('prompt').textContent.includes('柚子')"));
   await js("$('details').close();$('dubScreen').muted=true;showDub('ja')");
   await until(()=>js("$('dubScreen').readyState>=2"));
   await js("$('dubScreen').currentTime=2.9");
   await until(()=>js("!$('dubScreen').seeking&&$('dubScreen').readyState>=2"));
   if(!i)await screen('mobile-dub');
   assert.ok(await js("$('dubCinema').scrollWidth<=$('dubCinema').clientWidth"));
   await js("all('#dubButtons button')[2].click()");
   await until(()=>js("!$('dubScreen').seeking&&$('dubScreen').readyState>=2&&Math.abs($('dubScreen').currentTime-2.9)<.05"));
   await js("all('#dubButtons button')[1].click();$('dubEdit').click()");
   assert.ok(await js("film.shots.length===3&&film.shots[0].dialogue[0].subtitle==='小满，救命！'&&film.characters[0].voice.provider==='kokoro-ja'&&!$('json').disabled"));
   assert.ok(await js("$('details').scrollWidth<=$('details').clientWidth"));
   if(!i){await screen('mobile-lines');await width(1400,960);await js("openDialogue()");await screen('dialogue')}
   await js("const kind=document.querySelector('[data-line=kind]');kind.value='thought';kind.dispatchEvent(new Event('change'))");
   assert.ok(await js("film.shots[0].dialogue[0].kind==='thought'&&!film.shots[0].dialogue[0].visemes&&!$('json').disabled"));
   await js("const slot=document.querySelector('[data-line=end]');slot.value=2;slot.dispatchEvent(new Event('input'))");
   assert.ok(await js("$('json').disabled&&!$('errText').hidden"));
   await js("$('details').close();showDub('story')");
   await until(()=>js("$('dubScreen').readyState>=2&&$('dubCinema').open"));
   await js("$('dubEdit').click()");
   assert.ok(await js("film.narrator.voice==='15'&&film.shots.every(s=>s.dialogue[0].speaker==='@narrator')&&!$('json').disabled"));
   assert.deepEqual(errors,[]);console.log('PASS',file)
 }
 await until(async()=>(await readdir(downloads)).includes('H01-film.json'));
 const film=JSON.parse(await readFile(join(downloads,'H01-film.json'),'utf-8'));
 assert.equal(film.shots.length,2);assert.equal(film.style,'H01');
 if(process.env.SHOTS)await writeFile(join(process.env.SHOTS,'gallery-film.json'),JSON.stringify(film));
} finally {
 if(proc.exitCode===null)proc.kill('SIGTERM');
 await exited.catch(()=>{});await rm(profile,{recursive:true,force:true,maxRetries:3})
}
