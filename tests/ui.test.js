/* Run the UI state machine with phone callbacks and a minimal DOM. No device API is invoked. */
const vm=require('vm'),fs=require('fs'),assert=require('assert');
const code=fs.readFileSync('assets/app.js','utf8');
const els={},listeners={},calls=[],make=id=>els[id]||(els[id]={
 id,innerHTML:'',textContent:'',style:{setProperty(){}},classList:{add(){},remove(){},toggle(){}},
 setAttribute(){},removeAttribute(){},clientWidth:354,clientHeight:223,parentNode:{querySelector(){return {clientHeight:200}},firstChild:{textContent:'Label'}},
 getContext(){return new Proxy({},{get:(_,p)=>p.startsWith('create')?()=>({addColorStop(){}}):()=>{}})}
});
const example={api:35,subscription0:66,subscription1:67,dbm:-89,lte:-90,nr:-83,rat:20,flight:0,sim0:'Carrier A',sim1:'Carrier B',defaultSlot:0,permission:0,shizuku:1,shPermission:0,rx:2000,tx:300,level:3};
const env={localStorage:{},console,document:{body:make('body'),documentElement:make('html'),getElementById:make,
 addEventListener:(k,fn)=>listeners[k]=fn},addEventListener(){},setTimeout(){},clearTimeout(){},setInterval(){},clearInterval(){},
 requestAnimationFrame(){},cancelAnimationFrame(){},scrollTo(){},
 Radio:{read:s=>JSON.stringify({...example,selected:s})},prompt:(k,v)=>{calls.push([k,v]);return /^(root|shizuku)-/.test(k)?'started':'ok'}};
env.window=env;vm.createContext(env);vm.runInContext(code,env);
function ev(s){return vm.runInContext(s,env)}
function click(k){listeners.click({target:{closest:()=>({dataset:{do:k}})}})}
assert.equal(els.generation.textContent,'5G');assert.equal(els.html.dir,'rtl');
assert(els.power.innerHTML.includes('-83'));assert(els.root.innerHTML.includes('NR + LTE'));
click('mode/lte');click('apply');assert.equal(calls.length,0);click('radio');assert.equal(calls.pop()[0],'radio');
click('sims');click('slot/1');click('via');click('method/shizuku');click('mode/nr');click('apply');
assert.equal(ev('current'),'apply');assert.equal(calls.length,0);
click('confirm');assert.equal(calls.pop()[0],'shizuku-1-nr');assert(ev('pending'));
example.result=2;ev('poll()');assert(!ev('pending'));
click('via');click('method/root');click('mode/dual');click('apply');click('confirm');assert.equal(calls.pop()[0],'root-1-dual');
example.result=3;ev('poll()');assert(!ev('pending'));
example.rat=13;ev('poll()');assert.equal(els.generation.textContent,'4G');assert(els.power.innerHTML.includes('-90'));
example.flight=1;ev('poll()');assert.equal(els.generation.textContent,'OFF');example.flight=0;
click('go/settings');click('language');click('lang/en');assert.equal(els.html.dir,'ltr');
click('telegram');click('github');assert.deepEqual(calls.splice(0).map(x=>x[0]),['telegram','github']);
click('interval');click('every/5');click('color/1');click('reduce');
assert.equal(JSON.parse(env.localStorage.hmz).interval,5);assert.equal(ev('cfg.accent'),1);
click('go/stats');example.rx+=1000;ev('prev.time-=5000;poll()');
assert(ev('historyPoints.at(-1).down')>199);click('report');assert.equal(calls.pop()[0],'copy');
ev('for(let i=0;i<70;i++)poll()');assert.equal(ev('historyPoints.length'),60);
click('clear');click('reset');assert.equal(ev('historyPoints.length'),1);
click('go/home');example.permission=-1;example.rat=0;ev('poll()');click('apply');assert.equal(ev('current'),'access');click('permit');assert.equal(calls.pop()[0],'permit');
for(const s of ['guide','sims','access','via','interval','language','tile','clear']){click(s);assert(els.sheet.innerHTML.includes('modalName'));ev('goBack()');assert.equal(ev('current'),'')}
example.permission=0;example.carrier='<script>';ev('poll()');assert(!els.carrier.innerHTML.includes('<script>'));
console.log('PASS: language, SIM selection, manual action, Shizuku/root confirmation, readings, traffic, interval, settings, links, history, clipboard, denial, back, escaping.');
example.rat=13;example.badge1=3;ev('poll()');assert.equal(els.generation.textContent,'5G');assert.equal(els.tech.textContent,'NR · NSA');
example.badge1=5;ev('poll()');assert.equal(els.generation.textContent,'5G+');
example.badge1=1;ev('poll()');assert.equal(els.generation.textContent,'4G+');
click('apply');example.subscription1=82;click('confirm');assert(!ev('pending'));assert.equal(calls.length,0);
example.flight=1;ev('poll()');click('apply');assert.equal(ev('current'),'flightWarning');click('close');example.flight=0;ev('poll()');
click('apply');click('confirm');assert.deepEqual(calls.pop(),['root-1-dual','82']);ev('poll()');assert.equal(ev('current'),'notApplied');click('useManual');assert.equal(ev('current'),'apply');assert.equal(ev('cfg.via'),'manual');click('close');
click('go/settings');click('light');assert(ev('cfg.light'));
click('units');click('unit/byte');assert(ev('rate(1000000)').includes('MB/s'));assert(ev('rate(1234)').includes('KB/s'));
Object.assign(example,{nrRsrp:2147483647,lteRsrp:-94,nrRsrq:-9,lteSinr:12,validated:true,vpn:true,transport:1});
ev('poll()');click('go/tools');assert.equal(els.diagTitle.textContent,'Internet available');assert.equal(els.vpn.textContent,'Yes');
example.validated=false;example.portal=true;ev('poll()');assert.equal(els.diagTitle.textContent,'Network sign-in needed');
example.portal=false;example.transport=-1;ev('poll()');assert.equal(els.diagTitle.textContent,'No active connection');
click('go/stats');assert.equal(els.nrRsrp.textContent,'—');assert.equal(els.lteRsrp.textContent,'-94');
click('hold');const before=ev('historyPoints.length');ev('poll()');assert.equal(ev('historyPoints.length'),before);click('hold');assert(!ev('held'));
for(let i=0;i<15;i++)click('capture');assert.equal(ev('records.length'),12);
assert(!JSON.stringify(env.localStorage.hmzReadings).includes('subscription'));
click('records');click('remove/2');assert.equal(ev('records.length'),11);
click('eraseAsk');click('erase');assert.deepEqual(JSON.parse(env.localStorage.hmzReadings),[]);
click('share');const pair=calls.pop();assert.equal(pair[0],'share');assert(pair[1].includes('RSRP -94 dBm'));
assert(!pair[1].includes('subscription1'));
ev('window.setActive(false)');assert(!ev('active'));ev('window.setActive(true)');assert(ev('active'));
console.log('PASS: badges, switched subscription, airplane mode, manual fallback, units, theme, diagnostics, missing readings, freeze, snapshots, deletion, share, background.');
