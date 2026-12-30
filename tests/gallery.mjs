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
 for(const [i,file] of files.entries()){
   const url=pathToFileURL(file).href;
   await width(1440,920);
   await call('Page.navigate',{url});
   await until(()=>js("location.href==="+JSON.stringify(url)+" && document.querySelectorAll('.tile').length===100"));
   assert.deepEqual(errors,[]);
   assert.equal(await js("all('.views')[0].children.length"),2);
   if(i===0)await screen('desktop');
   await js("openFilm(false);$('screen').muted=true;$('screen').preload='auto';$('screen').load()");
   await until(()=>js("$('cinema').open&&$('screen').readyState>=2"));
   assert.equal(await js("Math.abs($('screen').duration-72)<.04&&$('screen').videoWidth===1280&&$('screen').paused&&subtitles.mode==='disabled'"),true);
   await js("$('screen').currentTime=19.74");
   await until(()=>js("!$('screen').seeking&&$('screen').readyState>=2"));
   if(i===0)await screen('movie');
   assert.equal(await js("$('takeLook').click();selected.id==='B03'&&!$('cinema').open&&$('details').open"),true);
   await js("$('details').close()");
   await until(()=>js("location.hash===''"));

   await js("all('.views')[0].lastChild.click()");
   assert.equal(await js("view"),'proofs');
   if(i===0)await screen('proofs');
   if(i<2)assert.equal(await js("Promise.all(Object.values(data.images).map(async url=>{const im=new Image();im.src=url;await im.decode();return im.naturalWidth===1983})).then(r=>r.every(Boolean))"),true);
   if(i===0)assert.equal(await js("data.styles.every(s=>{showStyle(s.id);$('story').value='松枝上的落雪滑落\\n小鸟展翅掠过山谷';compile();const ok=film.style===s.id&&film.shots.length===2&&$('prompt').textContent.includes(s.look)&&$('prompt').textContent.includes(s.code);setRoute('cloud');const v=ok&&$('prompt').textContent.split(s.look).length===3;setRoute('agent');return v})"),true);
   await js("showStyle('H01');$('story').value='一只白鹤穿过清晨的竹林\\n它飞向山谷，沿着水面掠过石桥';$('anchor').value='丹顶，黑色飞羽，脚上有一圈金环';compile()");
   assert.equal(await js("$('detailArt').querySelector('img').naturalWidth===1983 || $('detailArt').querySelector('img').decode().then(()=>true)"),true);
   if(i===0)await screen('composer');
   assert.equal(await js("!!$('details').open&&location.hash==='#H01'"),true);
   assert.equal(await js("$('cloud').click();$('provider').options.length"),26);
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
   await js("$('leave').click()");
   await js("showStyle('D01');$('agent').click();$('story').value='The wind lifts the blue kite.';compile()");
   if(i===0)await screen('phone-details');
   assert.equal(await js("$('details').scrollWidth<=$('details').clientWidth&&$('prompt').textContent.includes(selected.en_look)"),true);
   await js("$('details').close();stars.clear();localStorage.removeItem('anime-studio.bookmarks')");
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
