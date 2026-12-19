'use strict';
const $=id=>document.getElementById(id);
const paths={
 tools:'M12 2a10 10 0 1 1-10 10A10 10 0 0 1 12 2ZM8 16l2.5-5.5L16 8l-2.5 5.5L8 16Z',
 flight:'M2 14l9-5V4c0-2 2-2 2 0v5l9 5v2l-9-2v5l3 2v1l-4-1-4 1v-1l3-2v-5l-9 2Z',
 wifi:'M2 8q10-9 20 0M5 12q7-6 14 0m-11 4q4-3 8 0M12 20v.2',
 share:'M18 7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 1 0 0 5Zm0 15a2.5 2.5 0 1 0 0-5 2.5 2.5 0 1 0 0 5ZM5 14.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM7.3 13.3l8.4 4.9m-8.4-7.5 8.4-4.9',
 pause:'M8 5v14m8-14v14',play:'M6 4l13 8-13 8Z',
 sun:'M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5M20 20l-1.5-1.5M20 4l-1.5 1.5M4 20l1.5-1.5',
 home:'M3 10 12 3l9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1Z',
 stats:'M3 12h4l3-9 4 18 3-9h4',
 settings:'M9 3h6l.6 2.4 2 .9 2.3-.9 2.5 4.4-2 1.7v2l2 1.7-2.5 4.2-2.5-.8-1.8 1.1-.6 2H9l-.6-2-2-1.1-2.3.8-2.5-4.2 2-1.7v-2l-2-1.7 2.5-4.4 2.3.9 2-.9Z M15.5 12.5a3.5 3.5 0 1 1-7 0 3.5 3.5 0 1 1 7 0',
 refresh:'M20 5v6h-6M4 19v-6h6M5 8A8 8 0 0 1 20 11M4 13a8 8 0 0 0 15 3',
 sim:'M5 3h9l5 5v13H5Z M9 12h6v5H9Z M12 12v5',
 down:'M6 9l6 6 6-6',left:'M15 5l-7 7 7 7',right:'M9 5l7 7-7 7',
 arrow:'M20 12H4m7-7-7 7 7 7',next:'M4 12h16m-7-7 7 7-7 7',
 dl:'M12 3v17m-7-7 7 7 7-7',ul:'M12 21V4m-7 7 7-7 7 7',
 check:'m4.5 12.5 5 5 10-11',close:'M6 6l12 12M18 6 6 18',
 info:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 11v5m0-9v.3',
 signal:'M4 20v-3m5 3v-8m5 8V8m5 12V3',
 lte:'M3 20v-4m6 4v-9m6 9V6m6 14V2',
 nr:'M7 6a8 8 0 1 0 10 0 M3.5 3a12 12 0 0 0 0 17m17-17a12 12 0 0 1 0 17M14 12a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
 dual:'M12 10l-5 11h10Zm-3 7h6M9 6q-4 4 0 8m6-8q4 4 0 8M6 3q-7 7 0 14M18 3q7 7 0 14',
 cell:'M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14M8 8a6 6 0 0 0 0 8M16 8a6 6 0 0 1 0 8M14 12a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
 controls:'M3 7h4m4 0h10M3 17h10m4 0h4M7 5h4v4H7ZM13 15h4v4h-4Z',
 language:'M2 5h12M8 2v3M5 9q2 5 7 7m0-11q-1 8-9 12m9 4 5-12 5 12m-8-4h6',
 power:'M12 2v10M6 5a9 9 0 1 0 12 0',
 clock:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M12 6v6l4 2',
 shield:'M12 2 3 6v6q0 6 9 10 9-4 9-10V6Zm-4 10 3 3 5-6',
 palette:'M12 2a10 10 0 0 0 0 20q4 0 3-3t3-4q4 0 4-4a10 10 0 0 0-10-9ZM6 12v.2M9 7v.2M15 7v.2M18 11v.2',
 external:'M14 4h6v6M20 4l-9 9M9 5H4v15h15v-5',
 copy:'M9 9h12v12H9ZM4 15H3V3h12v2',
 tile:'M3 3h7v7H3Zm11 0h7v7h-7ZM3 14h7v7H3Zm11 0h7v7h-7Z',
 pin:'M4 4h16v6l-5 3v4H9v-4l-5-3ZM12 17v5',
 telegram:'M2 11 22 3l-4 18-7-5-4 3v-5Zm5 3L18 7l-7 9',
 github:'M9 22v-4c-4 1-4-2-6-2m12 6v-4q0-2-1-2c4-.5 7-2 7-7q0-2-2-4c.5-2 0-3 0-3s-2 0-4 1q-3-1-6 0Q7 2 5 2q-.5 1 0 3-2 2-2 4c0 5 3 6.5 7 7q-1 0-1 2'
};
paths.nr=paths.cell;
function icon(id,cls=''){return '<svg class="'+cls+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+(['signal','lte'].includes(id)?2.7:1.85)+'" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+paths[id]+'"/></svg>'}
const escapeText=s=>String(s==null?'':s).replace(/[&<>"']/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[x]));
const defaults={bytes:false,light:false,lang:'fa',slot:-1,mode:'dual',via:'manual',accent:0,reduce:false,interval:2};
let cfg={...defaults};
try{
 const prefs=JSON.parse(localStorage.hmz||'{}');
 for(const k of Object.keys(defaults))if(typeof prefs[k]===typeof defaults[k])cfg[k]=prefs[k]
}catch(e){}
for(const [k,allowed] of Object.entries({slot:[-1,0,1],lang:['fa','en'],mode:['lte','dual','nr'],via:['manual','shizuku','root'],accent:[0,1,2],interval:[1,2,5,10]})){
 if(!allowed.includes(cfg[k]))cfg[k]=defaults[k]
}
const save=()=>{try{localStorage.hmz=JSON.stringify(cfg)}catch(e){notify(t('تنظیمات فقط در این جلسه اعمال شد.','Preferences apply to this session only.'))}};
const fa=()=>cfg.lang==='fa', t=(a,b)=>fa()?a:b;
const arrow=()=>icon(t('arrow','next')),chevron=()=>icon(t('left','right'));
const colors=['206,250,101','114,226,255','200,174,255'];
let held=false,active=true,reviewSlot=null,reviewSub=null,slotKey='',reviewMode='',reviewVia='';
let page='home',current='',state={},prev=null,historyPoints=[],timer,snack,anim,pending=false,busyAt=0,sessionStart=null;
const methods=()=>({manual:t('تنظیمات گوشی','System settings'),shizuku:'Shizuku',root:'Root'});
const labels=()=>({home:t('خانه','Home'),stats:t('پایش شبکه','Monitor'),tools:t('ابزارها','Tools'),settings:t('تنظیمات','Settings')});
const modes=()=>({
 lte:['4G','LTE Only',t('فقط 4G فعال می‌ماند. برای تماس به VoLTE نیاز دارید.','LTE only. Voice calls may require VoLTE.')],
 dual:['5G','NR + LTE',t('گوشی بر اساس پوشش شبکه بین 4G و 5G جابه‌جا می‌شود.','Your phone can switch between 4G and 5G as coverage changes.')],
 nr:['5G','NR Only',t('فقط 5G مستقل (SA). خارج از پوشش ممکن است آنتن قطع شود.','Standalone 5G only. Service may drop outside SA coverage.')]
});
const modeName=()=>modes()[cfg.mode].slice(0,2).join(' · ');
function notify(msg){clearTimeout(snack);$('toast').textContent=msg;$('toast').className='visible';snack=setTimeout(()=>$('toast').className='',3200)}
function native(action,value=''){
 if(!window.Radio)return 'unavailable';
 try{return window.prompt(action,value)||'error'}catch(e){return 'error'}
}
function openAction(action,arg=''){
 const r=native(action,arg);
 if(['error','unavailable'].includes(r))notify(t('این گزینه روی گوشی در دسترس نیست.','This option is unavailable on your phone.'));
 else if(r==='settings'&&action==='radio')notify(t('منوی رادیو در دسترس نبود. تنظیمات شبکه باز شد.','Radio info unavailable. Opened network settings.'));
 else if(action==='copy')notify(t('گزارش کپی شد','Report copied'));
 return r;
}
function metric(ico,name,val,id){return '<div class="stat"><small class="row">'+icon(ico)+name+'</small><b dir="ltr" id="'+id+'">'+val+'</b></div>'}
function metrics(){return '<div class="metrics">'+metric('signal',t('قدرت سیگنال','Signal'),'–','power')+metric('dl',t('دانلود','Download'),'–','rx')+metric('ul',t('آپلود','Upload'),'–','tx')+'</div>'}
function row(act,ico,name,desc='',tail=chevron()){
 return '<button class="detail" data-do="'+act+'"><span class="iconbox">'+icon(ico)+'</span><b>'+name+(desc?'<small>'+desc+'</small>':'')+'</b>'+tail+'</button>'
}
function sub(name){return '<h3 class="subheading">'+name+'</h3>'}
function flat(name,id){return '<div class="detail flat"><b>'+name+'</b><bdi id="'+id+'">–</bdi></div>'}
function button(act,text,primary=true,ic=''){return '<button class="'+(primary?'primary':'secondary')+'" data-do="'+act+'">'+text+ic+'</button>'}
function home(){
 return '<section class="hero"><canvas id="art"></canvas><div class="hero-head"><div class="topbar"><div class="row">'+icon('cell')+t('شبکه فعلی','Current network')+'</div><span class="live" id="live" dir="ltr"></span></div><div class="net"><strong id="generation" dir="ltr"></strong><bdi id="tech"></bdi></div><div class="row carrier" id="carrier"></div><button hidden class="grant" data-do="access" id="grant">'+icon('shield')+t('نمایش اطلاعات سیم‌کارت','Show SIM details')+'</button></div>'+metrics()+'</section>'+
 '<div class="between headline"><h2>'+t('حالت شبکه','Network mode')+'</h2><button class="textbtn" data-do="guide">'+icon('info')+t('راهنما','Guide')+'</button></div>'+
 '<div class="choices">'+Object.entries(modes()).map(([k,v])=>'<button data-do="mode/'+k+'" aria-pressed="'+(cfg.mode===k)+'" class="mode '+(cfg.mode===k?'selected':'')+'">'+icon(k,'glyph')+'<i class="ring">'+icon('check')+'</i><strong>'+v[0]+'</strong><span>'+v[1]+'</span></button>').join('')+'</div>'+
 '<p class="mode-info">'+icon('info')+'<span>'+modes()[cfg.mode][2]+'</span></p>'+
 '<button class="primary" data-do="apply" id="apply"></button><button class="textbtn" id="methodLine" data-do="via">'+icon('controls')+t('روش تغییر','Method')+' · '+methods()[cfg.via]+icon('down')+'</button>';
}
function monitor(){
 const tools='<div class="row plotActions"><button class="textbtn" data-do="hold" id="holdBtn"></button><button class="round" data-do="clear" aria-label="'+t('شروع دوباره','Reset')+'">'+icon('refresh')+'</button></div>';
 return '<div class="between"><h1>'+labels().stats+'</h1>'+tools+'</div>'+
 '<div class="card plot"><div class="between"><h2>'+t('ترافیک دیتای موبایل','Mobile data rates')+'</h2><small dir="ltr" id="duration"></small></div><canvas id="rates"></canvas>'+metrics()+'</div>'+
 '<div class="card plot"><div class="between"><h2>'+t('قدرت سیگنال','Signal history')+'</h2><small dir="ltr">dBm</small></div><canvas id="strength"></canvas><div class="between" id="range"></div></div>'+
 '<p class="copy">'+t('نمودار سرعت، ترافیک دیتای همهٔ سیم‌کارت‌ها را نشان می‌دهد. سیگنال برای سیم‌کارت انتخابی است.','Traffic is measured across all mobile SIMs. Signal is measured for the selected SIM.')+'</p>'+
 '<div class="split">'+button('capture',t('ثبت نمونه','Save reading'),false,icon('pin'))+button('records',t('مقایسه','Compare'),false,icon('clock'))+'</div>'+
 '<div class="between headline"><h2>'+t('مشخصات سیگنال','Radio readings')+'</h2><button class="textbtn" data-do="definitions">'+icon('info')+t('راهنما','Guide')+'</button></div>'+
 '<div class="card readings"><div class="measure head"><b>'+t('شاخص','Metric')+'</b><b>4G / LTE</b><b>5G / NR</b></div>'+
 [['Rsrp','RSRP','dBm'],['Rsrq','RSRQ','dB'],['Sinr','SINR','dB']].map(([key,title,unit])=>'<div class="measure"><span>'+title+' <small>'+unit+'</small></span><b id="lte'+key+'"></b><b id="nr'+key+'"></b></div>').join('')+'</div>'+
 '<p class="copy" id="radioNote"></p>'+
 '<div class="card">'+flat(t('اپراتور','Operator'),'operator')+flat(t('نشان شبکه','Network indicator'),'type')+flat(t('نوع اتصال اصلی سیم‌کارت','Base radio technology'),'base')+flat(t('اتصال اینترنت','Internet connection'),'transport')+flat(t('رومینگ','Roaming'),'roam')+flat(t('دریافت از شروع پایش','Session received'),'received')+flat(t('ارسال از شروع پایش','Session sent'),'sent')+'</div>'+
 '<div class="split bottom">'+button('report',t('کپی گزارش','Copy report'),false,icon('copy'))+button('share',t('اشتراک‌گذاری','Share'),false,icon('share'))+'</div>';
}
function toolsPage(){
 return '<h1>'+labels().tools+'</h1><section class="card diagnostic"><div class="diagHead"><span id="diagIcon"></span><div><small>'+t('وضعیت اینترنت','Internet status')+'</small><h2 id="diagTitle"></h2></div></div><p id="diagBody"></p><button id="diagButton" data-do="internet" class="secondary"></button></section>'+
 sub(t('بررسی اتصال','Connection checks'))+'<div class="card">'+
 flat(t('مسیر اینترنت','Connection'),'linkType')+flat(t('دیتای سیم‌کارت انتخابی','Selected SIM data'),'simData')+flat(t('سیم‌کارت پیش‌فرض دیتا','Default data SIM'),'dataSim')+
 flat(t('اتصال با محدودیت مصرف','Metered network'),'metered')+flat('VPN','vpn')+
 flat(t('حالت پرواز','Flight mode'),'flightState')+'</div>'+
 sub(t('دسترسی سریع','Shortcuts'))+
 '<div class="shortcuts">'+[['mobile','cell',t('حالت خودکار','Auto network')],['internet','controls',t('پنل اینترنت','Internet panel')],['wifi','wifi',t('وای‌فای','Wi-Fi')],['sim','sim',t('سیم‌کارت‌ها','SIM settings')],['usage','stats',t('مصرف دیتا','Data usage')],['flight','flight',t('حالت پرواز','Flight mode')]].map(([key,image,label])=>'<button data-do="'+key+'">'+icon(image)+'<b>'+label+'</b></button>').join('')+'</div>'+
 '<p class="copy">'+t('اگر بعد از محدود کردن شبکه ارتباط قطع شد، «حالت خودکار» را باز کنید و در تنظیمات سیم‌کارت، شبکهٔ خودکار را انتخاب کنید.','If calls or data stop after restricting the network, open Auto network and select automatic mode in SIM settings.')+'</p>';
}
function yesNo(v){return v==null?'—':v?t('بله','Yes'):t('خیر','No')}
function connection(m){return ({'-1':t('قطع','Offline'),0:t('دیتای موبایل','Mobile data'),1:'Wi-Fi',9:'Ethernet',17:'VPN'})[m.transport]||'—'}
function updateTools(m){
 let label,hint,act='internet',button=t('باز کردن پنل اینترنت','Open internet panel'),kind='info';
 if(m.validated){
  label=t('اینترنت در دسترس است','Internet available');kind='check';
  hint=t('اندروید دسترسی به اینترنت را روی مسیر فعلی تأیید کرده است.','Android reports internet access on the current connection.');
  if(m.transport===1)hint+=' '+t('برای بررسی دیتای موبایل، وای‌فای را موقتاً از پنل اینترنت خاموش کنید.','To check mobile data, temporarily turn off Wi-Fi in the internet panel.');
 }else if(m.portal){
  label=t('شبکه نیاز به ورود دارد','Network sign-in needed');hint=t('اعلان ورود به شبکه را در گوشی باز کنید و مراحل اتصال را انجام دهید.','Use the network sign-in notification on your phone to connect.');act='wifi';button=t('تنظیمات وای‌فای','Wi-Fi settings')
 }else if(m.flight){
  label=t('حالت پرواز روشن است','Flight mode is on');hint=t('برای اتصال به شبکهٔ سیم‌کارت، حالت پرواز را خاموش کنید.','Turn off flight mode to reconnect to a cellular network.');act='flight';button=t('تنظیمات حالت پرواز','Flight mode settings')
 }else if(m.transport===-1){
  label=t('اتصال فعالی وجود ندارد','No active connection');
  hint=t('وای‌فای یا دیتای موبایل را روشن کنید. در صورت نبود آنتن، حالت شبکه را به خودکار برگردانید.','Enable Wi-Fi or mobile data. If service is lost, restore automatic network mode.');
 }else{
  label=t('اینترنت تأیید نشده','Internet unconfirmed');hint=t('اندروید هنوز دسترسی را تأیید نکرده است. مسیر اینترنت و تنظیمات سیم‌کارت را بررسی کنید.','Android has not confirmed internet access. Check the connection and SIM settings.');
 }
 $('diagIcon').innerHTML=icon(kind);$('diagIcon').className=kind==='check'?'good':'wait';$('diagTitle').textContent=label;$('diagBody').textContent=hint;
 $('diagButton').setAttribute('data-do',act);$('diagButton').innerHTML=button+icon('external');
 $('linkType').textContent=connection(m);$('simData').textContent=m.flight?t('قطع','Off'):({0:t('قطع','Disconnected'),1:t('در حال اتصال','Connecting'),2:t('متصل','Connected'),3:t('تعلیق','Suspended'),4:t('در حال قطع','Disconnecting')})[m.dataState]||'—';
 $('dataSim').textContent=m.defaultSlot==null?'—':simName(m.defaultSlot);$('metered').textContent=yesNo(m.metered);
 $('vpn').textContent=yesNo(m.vpn);$('flightState').textContent=yesNo(m.flight)
}
function radioReading(k,m=state){
 const v=m[k],range={nrRsrp:[-156,-31],lteRsrp:[-140,-43],nrRsrq:[-43,20],lteRsrq:[-34,3],nrSinr:[-23,40],lteSinr:[-20,30]}[k];
 return m.flight||!range||!Number.isFinite(v)||v<range[0]||v>range[1]?null:v
}
function baseRadio(){
 if(state.flight)return '—';
 return ({20:'NR',19:'LTE+',13:'LTE',15:'HSPA+',10:'HSPA',9:'HSUPA',8:'HSDPA',3:'UMTS',2:'EDGE',1:'GPRS'})[state.rat]||'—'
}
function networkReport(){
 const plain=v=>String(v||'—').replace(/[\r\n\u202a-\u202e\u2066-\u2069]/g,' ').slice(0,100);
 return ['HMZ 5G  ·  4.0.0',new Date().toLocaleString(fa()?'fa-IR':'en-GB'),simName(slot()),
 ...['operator','type','base','power','transport','roam','received','sent'].map(k=>$(k).parentNode.firstChild.textContent+' • '+plain($(k).textContent)),
 ...['lte','nr'].map(s=>s.toUpperCase()+'  '+['Rsrp','Rsrq','Sinr'].map(key=>key.toUpperCase()+' '+$(s+key).textContent+($(s+key).textContent==='—'?'':key==='Rsrp'?' dBm':' dB')).join(' / '))].join('\n')
}
let records=[];
try{const list=JSON.parse(localStorage.hmzReadings||'[]');if(Array.isArray(list))records=list.filter(r=>r&&Number.isFinite(r.time)&&valid(r.signal)&&[0,1,-1].includes(r.sim)).slice(0,12)}catch(e){}
function storeRecords(){
 try{localStorage.hmzReadings=JSON.stringify(records);return true}catch(e){return false}
}
function capture(){
 const signal=power();
 if(!valid(signal))return notify(t('هنوز عدد معتبر سیگنال دریافت نشده است.','No valid signal reading yet.'));
 const sim=slot();
 records.unshift({time:Date.now(),sim:sim===0||sim===1?sim:-1,tech:network().join(' '),signal,base:baseRadio()});
 records=records.slice(0,12);
 notify(storeRecords()?t('نمونه روی گوشی ذخیره شد.','Saved on this device.'):t('نمونه فقط در این جلسه قابل استفاده است.','Reading kept for this session only.'))
}
function historyView(){
 const signal=power();
 return '<p>'+t('۱۲ نمونهٔ آخر روی گوشی می‌ماند. برای مقایسهٔ دقیق‌تر، نمونه‌های یک سیم‌کارت با فناوری یکسان را ببینید.','The last 12 readings stay on this device. Compare the same SIM and radio technology.')+'</p>'+
 (records.length?'<div class="card">'+records.map((r,i)=>{
  const comparable=valid(signal)&&r.sim===slot()&&r.base===baseRadio()&&r.base!=='—';
  const diff=comparable?signal-r.signal:0;
  const delta=comparable?'<small>'+t('تغییر تا الان ','Change to now ')+'<bdi dir="ltr">'+(diff>0?'+':'')+diff+' dB</bdi></small>':'';
  return '<div class="detail history"><b><bdi dir="ltr">'+simName(r.sim)+' · '+escapeText(r.tech)+'</bdi><small>'+new Date(r.time).toLocaleString(fa()?'fa-IR':'en-GB',{month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'})+'</small>'+delta+'</b><bdi dir="ltr">'+r.signal+' dBm</bdi><button class="round" aria-label="'+t('حذف نمونه','Delete reading')+'" data-do="remove/'+i+'">'+icon('close')+'</button></div>'
 }).join('')+'</div>':'<div class="card empty">'+icon('clock')+t('هنوز نمونه‌ای ثبت نکردید.','No readings saved yet.')+'</div>')+
 button('captureHere',t('ثبت سیگنال فعلی','Save current signal'),true,icon('pin'))+
 (records.length?button('eraseAsk',t('حذف همهٔ نمونه‌ها','Delete all readings'),false):'')
}

function settings(){
 return '<h1>'+labels().settings+'</h1><div class="card">'+
 row('language','language',t('زبان برنامه','App language'),t('فارسی','English'))+
 row('via','controls',t('روش تغییر شبکه','Switching method'),methods()[cfg.via])+
 row('interval','clock',t('فاصله نمونه‌برداری','Sampling interval'),cfg.interval+t(' ثانیه',' seconds'))+
 row('units','dl',t('واحد سرعت','Speed units'),cfg.bytes?'MB/s · KB/s':'Mbps · Kbps')+
 row('light','sun',t('حالت روشن','Light theme'),'','<span role="switch" aria-checked="'+cfg.light+'" class="switch '+(cfg.light?'on':'')+'"><i></i></span>')+
 '<div class="detail"><span class="iconbox">'+icon('palette')+'</span><b>'+t('رنگ اصلی','Accent')+'</b><div class="swatches">'+colors.map((c,i)=>'<button aria-label="'+[t('لیمویی','Lime'),t('آبی','Blue'),t('بنفش','Lilac')][i]+'" style="background:rgb('+c+')" data-do="color/'+i+'">'+(cfg.accent===i?icon('check'):'')+'</button>').join('')+'</div></div>'+
 row('reduce','stats',t('کاهش حرکت','Reduce motion'),'','<span role="switch" aria-checked="'+cfg.reduce+'" class="switch '+(cfg.reduce?'on':'')+'"><i></i></span>')+'</div>'+
 sub(t('مدیریت برنامه','App controls'))+'<div class="card">'+
 row('records','clock',t('نمونه‌های ذخیره‌شده','Saved readings'),records.length+' / 12')+
 row('guide','info',t('راهنمای حالت‌های شبکه','Network mode guide'))+
 row('access','shield',t('دسترسی تلفن','Phone permission'),'<span id="accessState"></span>')+
 row('tile','tile',t('ویجت و تنظیمات سریع','Widget & Quick Settings'))+'</div>'+
 sub(t('ارتباط با HMZ','Connect with HMZ'))+'<div class="card">'+
 row('telegram','telegram',t('کانال تلگرام','Telegram channel'),'<bdi dir="ltr">@hmz_ir</bdi>',icon('external'))+
 row('github','github',t('گیت‌هاب','GitHub'),'<bdi dir="ltr">IAMHamidrrezaa</bdi>',icon('external'))+'</div><div class="buildtag" dir="ltr">HMZ 5G &nbsp; · &nbsp; v4.0.0</div>';
}
function render(){
 document.documentElement.dir=t('rtl','ltr');document.documentElement.lang=cfg.lang;
 document.body.classList.toggle('reduce',cfg.reduce);
 document.documentElement.classList.toggle('light',cfg.light);
 document.documentElement.style.setProperty('--ink',cfg.light?['#406400','#006078','#644599'][cfg.accent]:'var(--accent)');
 const c=colors[cfg.accent];document.documentElement.style.setProperty('--rgb',c);document.documentElement.style.setProperty('--accent','rgb('+c+')');
 $('nav').innerHTML=Object.entries(labels()).map(([k,v])=>'<button data-do="go/'+k+'" class="'+(page===k?'active':'')+'" aria-current="'+(page===k?'page':'false')+'"><span>'+icon(k)+'</span>'+v+'</button>').join('');
 $('refresh').innerHTML=icon('refresh');$('refresh').ariaLabel=t('تازه‌سازی','Refresh');
 $('root').innerHTML=({home,stats:monitor,tools:toolsPage,settings})[page]();update();wave();
}
function network(){
 const m=state, tech=m.rat||0;
 if(m.flight)return ['OFF',t('حالت پرواز','Flight mode')];
 if(m.simState===1&&!m.sim0&&!m.sim1)return ['—',t('بدون سیم‌کارت','No SIM')];
 const badge=m['badge'+slot()];
 if(tech===20)return [badge===5?'5G+':'5G','NR · SA'];
 if([13,19].includes(tech)&&[3,4,5].includes(badge))return [badge===5?'5G+':'5G','NR · NSA'];
 if([13,19].includes(tech)&&[1,2].includes(badge))return ['4G+','LTE'];
 if([13,19].includes(tech)&&valid(m.nr))return ['4G','LTE · NR'];
 if([13,19].includes(tech))return ['4G',tech===19?'LTE+':'LTE'];
 if([3,5,6,8,9,10,12,14,15,17].includes(tech))return ['3G',''];
 if([1,2,4,7,11,16].includes(tech))return ['2G',''];
 return ['—',t('نامشخص','Unknown')];
}
const valid=v=>Number.isFinite(v)&&v<0&&v>=-160;
function power(){
 const m=state;
 if(m.flight||m.simState===1&&!m.sim0&&!m.sim1)return null;
 const x=m.rat===20?m.nr:[13,19].includes(m.rat)?m.lte:m.dbm;
 return valid(x)?x:valid(m.dbm)?m.dbm:null
}
const slot=()=>cfg.slot===-1?state.defaultSlot:cfg.slot;
function simName(i){return i===0||i===1?'SIM '+(i+1):'SIM'}
function rate(x){
 if(x==null)return '–';
 const n=x*(cfg.bytes?1:8)/1000,unit=cfg.bytes?'B/s':'bps';
 return n>=1000?(n/1000).toFixed(n>=10000?1:2)+' <em>M'+unit+'</em>':Math.round(n)+' <em>K'+unit+'</em>'
}
function update(){
 const m=state,net=network(),signal=power(),last=historyPoints[historyPoints.length-1]||{};
 $('sims').innerHTML=icon('sim')+simName(slot())+icon('down');
 if($('power')){
  $('power').innerHTML=signal!=null?signal+' <em>dBm</em>':m.level!=null&&!m.flight?m.level+' <em>/ 4</em>':'–';
  $('rx').innerHTML=rate(held&&page==='home'?null:last.down);$('tx').innerHTML=rate(held&&page==='home'?null:last.up)
 }
 if(page==='home'){
  const ready=m.permission===0;
  if(!ready&&!m.flight&&!m.rat&&m.simState!==1){net[0]='HMZ';net[1]=''}
  $('live').innerHTML='<i></i>'+(m.flight?'OFF':!m.api?'—':!ready?'SIM':m.simState===1&&!m.sim0&&!m.sim1?'NO SIM':'LIVE');
  $('live').classList.toggle('off',!!m.flight||!m.api||!ready||m.simState===1);
  $('generation').textContent=net[0];$('generation').classList.toggle('smallNet',net[0].length>=3);$('tech').textContent=net[1];
  $('carrier').hidden=!ready;$('grant').hidden=ready;
  $('carrier').innerHTML=icon('signal')+'<span>'+escapeText(m.carrier||m['sim'+slot()]||t('شبکه در دسترس نیست','No network'))+'</span>';
  $('apply').disabled=pending;
  $('apply').innerHTML=pending?t('در حال بررسی درخواست…','Checking request…'):((cfg.via==='manual'?t('انتخاب حالت شبکه','Choose network mode'):t('اعمال حالت شبکه','Apply network mode'))+arrow())
 }else if(page==='stats'){
  $('operator').textContent=m.carrier||'–';$('type').textContent=net.join(' · ').replace(/ · $/,'');
  $('base').textContent=baseRadio();
  let totalReadings=0;
  for(const band of ['nr','lte'])for(const k of ['Rsrp','Rsrq','Sinr']){
   const v=radioReading(band+k);if(v!=null)totalReadings++;
   $(band+k).textContent=v==null?'—':String(v)
  }
  $('radioNote').textContent=totalReadings?t('خط تیره یعنی گوشی این مقدار را گزارش نکرده است.','A dash means your device did not report this reading.'):t('اطلاعات دقیق سیگنال هنوز از مودم دریافت نشده است.','Detailed modem readings are currently unavailable.');
  $('holdBtn').innerHTML=held?icon('play')+t('ادامه','Resume'):icon('pause')+t('مکث نمودار','Freeze');
  $('holdBtn').classList.toggle('colored',held);
  $('transport').textContent=({'-1':t('قطع','Offline'),0:t('دیتای موبایل','Mobile data'),1:'Wi-Fi',9:'Ethernet',17:'VPN'})[m.transport]||'–';
  $('roam').textContent=m.roam==null?'–':m.roam?t('روشن','On'):t('خاموش','Off');
  for(const [id,k] of [['received','rx'],['sent','tx']]){
   const total=m[k]-(sessionStart||{})[k];$(id).textContent=m[k]>=0&&total>=0?(total/1e6).toFixed(2)+' MB':'–'
  }
  const duration=historyPoints.length>1?Math.round((historyPoints[historyPoints.length-1].time-historyPoints[0].time)/1000):0;
  $('duration').textContent=duration+' s';
  drawPlot('rates',['down','up']);drawPlot('strength',['power']);
  const vals=historyPoints.map(a=>a.power).filter(valid);
  $('range').innerHTML=vals.length?[t('کمینه ','Min ')+Math.min(...vals),t('میانگین ','Avg ')+Math.round(vals.reduce((a,b)=>a+b)/vals.length),t('بیشینه ','Max ')+Math.max(...vals)].map(x=>'<small dir="ltr">'+x+'</small>').join(''):'';
 }else if(page==='tools'){updateTools(m)}else $('accessState').textContent=m.permission===0?t('مجاز','Allowed'):t('نیاز به مجوز','Permission needed');
}
function reset(){prev=null;historyPoints=[];sessionStart=null;held=false;slotKey=''}
function poll(add=true){
 let data={};
 try{if(window.Radio)data=JSON.parse(window.Radio.read(cfg.slot))}catch(e){}
 if(cfg.slot!==-1&&data.selected!==cfg.slot){cfg.slot=-1;reset();save();try{data=JSON.parse(window.Radio.read(-1))}catch(e){}}
 const effective=cfg.slot===-1?data.defaultSlot:cfg.slot;
 const key=String(effective)+'/'+String(data['subscription'+effective]);
 if(slotKey&&slotKey!==key)reset();
 state=data;slotKey=key;
 if(pending&&data.result!==1&&data.api){
  pending=false;
  if(data.result===2)notify(t('اندروید تغییر را پذیرفت. اتصال به پوشش شبکه بستگی دارد.','Android accepted the change. Coverage determines your connection.'));
  else if(!current&&page==='home')sheet('notApplied');
  else notify(t('تغییر تأیید نشد. از تنظیمات گوشی استفاده کنید.','Change unconfirmed. Try system settings.'));
 }
 if(pending&&Date.now()-busyAt>32000){pending=false;notify(t('پاسخی دریافت نشد. حالت را در تنظیمات بررسی کنید.','No response. Check system settings.'))}
 if(add&&!held){
  const now=Date.now(),dt=prev?(now-prev.time)/1000:0;
  const delta=k=>dt>.1&&dt<cfg.interval*3+1&&data[k]>=0&&prev[k]>=0&&data[k]>=prev[k]?(data[k]-prev[k])/dt:null;
  if((!sessionStart||data.rx<sessionStart.rx||data.tx<sessionStart.tx)&&data.rx>=0&&data.tx>=0)sessionStart=data;
  historyPoints.push({time:now,down:delta('rx'),up:delta('tx'),power:power()});
  if(historyPoints.length>60)historyPoints.shift();prev={...data,time:now};
 }
 update();
 if(current==='via'&&$('shstate'))$('shstate').textContent=shstate();
}
function schedule(){clearInterval(timer);if(active&&!document.hidden)timer=setInterval(poll,1000*cfg.interval)}
function shstate(){
 return !state.shizuku?t('سرویس در دسترس نیست','Service unavailable'):state.shPermission===0?t('مجاز','Authorized'):t('نیاز به مجوز','Authorization needed')
}
function closeSheet(){$('shade').hidden=true;current='';document.body.style.overflow='';$('shell').removeAttribute('inert');$('nav').removeAttribute('inert')}
function sheet(name){
 current=name;let title='',body='';
 const card=x=>'<div class="card">'+x+'</div>';
 const p=x=>'<p>'+x+'</p>';
 function opt(k,ico,label,desc,chosen){return row(k,ico,label,desc,chosen?icon('check','checked'):chevron())}
 if(name==='notApplied'){
  title=t('تغییر شبکه تأیید نشد','Change unconfirmed');
  body=p(t('این گوشی یا نسخهٔ اندروید ممکن است تغییر مستقیم را نپذیرد. مجوز روش انتخابی و حالت شبکهٔ فعلی را بررسی کنید.','Your phone or Android version may not support direct changes. Check the selected method’s authorization and your current network setting.'))+
   button('useManual',t('ادامه با روش دستی','Continue manually'),true,icon('controls'))+
   button('mobile',t('باز کردن تنظیمات شبکه','Open network settings'),false,icon('external'))
 }else if(name==='flightWarning'){
  title=t('حالت پرواز روشن است','Flight mode is on');body=p(t('حالت پرواز را خاموش کنید، سپس دوباره حالت شبکه را انتخاب کنید.','Turn off flight mode before applying a network mode.'))+button('flight',t('تنظیمات حالت پرواز','Flight mode settings'))
 }else if(name==='records'){
  title=t('مقایسهٔ سیگنال','Compare readings');body=historyView()
 }else if(name==='eraseAsk'){
  title=t('حذف نمونه‌ها','Delete readings');
  body=p(t('همهٔ نمونه‌های ذخیره‌شده از این دستگاه حذف می‌شوند.','All saved readings will be removed from this device.'))+button('erase',t('حذف همه','Delete all'))+button('records',t('انصراف','Cancel'),false)
 }else if(name==='definitions'){
  title=t('شاخص‌های سیگنال','Signal metrics');
  body=p(t('RSRP قدرت سیگنال مرجع است. عدد نزدیک‌تر به صفر نشان‌دهندهٔ سیگنال قوی‌تر است.','RSRP measures reference signal power. A value closer to zero means a stronger signal.'))+
   p(t('RSRQ کیفیت سیگنال مرجع است. برای مقایسه در یک فناوری شبکه، عدد بزرگ‌تر معمولاً بهتر است.','RSRQ measures reference signal quality. A higher value usually means better quality on the same technology.'))+
   p(t('SINR نسبت سیگنال به تداخل و نویز است. عدد بالاتر یعنی سیگنال نسبت به نویز بهتر دریافت می‌شود. برای LTE مقدار RSSNR گوشی نمایش داده می‌شود.','SINR compares signal to interference and noise. A higher value indicates less relative interference. LTE uses the RSSNR reading.'))+
   p(t('نشان 5G روی شبکهٔ غیرمستقل ممکن است همراه با اتصال پایهٔ LTE دیده شود. نشان شبکه به‌تنهایی فعال بودن انتقال داده روی 5G را ثابت نمی‌کند.','The 5G badge may appear over an LTE anchor on non-standalone networks. A badge alone does not confirm active 5G data transfer.'))+button('close',t('متوجه شدم','Got it'))
 }else if(name==='units'){
  title=t('واحد سرعت','Speed units');
  body=card(opt('unit/bit','stats',t('مگابیت بر ثانیه','Megabits per second'),'Mbps · Kbps',!cfg.bytes)+opt('unit/byte','dl',t('مگابایت بر ثانیه','Megabytes per second'),'MB/s · KB/s',cfg.bytes))
 }else if(name==='language'){
  title=t('زبان برنامه','App language');body=card(opt('lang/fa','language','فارسی','',fa())+opt('lang/en','language','English','',!fa()))
 }else if(name==='interval'){
  title=t('فاصله نمونه‌برداری','Sampling interval');
  body=card([1,2,5,10].map(v=>opt('every/'+v,'clock',v+t(' ثانیه',' seconds'),'',cfg.interval===v)).join(''))+p(t('با تغییر فاصله، نمودارها از نو شروع می‌شوند.','Changing this interval restarts the charts.'));
 }else if(name==='sims'){
  title=t('انتخاب سیم‌کارت','Choose SIM');
  body=state.permission!==0?p(t('برای انتخاب سیم‌کارت، دسترسی تلفن را فعال کنید.','Enable phone access to select a SIM.'))+button('access',t('بررسی دسترسی','Review access')):
   card(opt('slot/-1','sim',t('سیم‌کارت پیش‌فرض دیتا','Default data SIM'),simName(state.defaultSlot),cfg.slot===-1)+[0,1].filter(i=>'sim'+i in state).map(i=>opt('slot/'+i,'sim',simName(i),escapeText(state['sim'+i]),cfg.slot===i)).join(''))+
   p(t('این انتخاب برای پایش و تغییر مستقیم شبکه است. سیم‌کارت پیش‌فرض گوشی عوض نمی‌شود.','This choice applies to monitoring and direct switching. Your phone’s default data SIM stays the same.'));
  body+=button('sim',t('تنظیمات سیم‌کارت‌ها','SIM settings'),false,icon('external'))
 }else if(name==='via'){
  title=t('روش تغییر شبکه','Switching method');
  body=card(opt('method/manual','controls',methods().manual,t('انتخاب نهایی با شماست','You make the final selection'),cfg.via==='manual')+
   opt('method/shizuku','shield','Shizuku','<span id="shstate">'+shstate()+'</span>',cfg.via==='shizuku')+
   opt('method/root','power','Root',t('فقط دستگاه روت‌شده','Rooted devices only'),cfg.via==='root'))+
   p(t('تغییر مستقیم به پشتیبانی گوشی و مجوز Shizuku یا روت نیاز دارد. قبل از هر تغییر از شما تأیید می‌گیریم.','Direct switching needs device support and Shizuku or root authorization. Each change requires confirmation.'));
  if(!state.shizuku)body+=button('launchShizuku',t('باز کردن Shizuku','Open Shizuku'),false);
  else if(state.shPermission!==0)body+=button('authorize',t('درخواست مجوز Shizuku','Authorize Shizuku'),false)
 }else if(name==='access'){
  title=t('دسترسی تلفن','Phone permission');
  body=p(t('برای تشخیص نوع شبکه و سیم‌کارت‌های فعال، اجازهٔ خواندن وضعیت تلفن لازم است. اطلاعات شبکه روی همین گوشی پردازش می‌شود. بدون این مجوز هم می‌توانید تنظیمات شبکه را باز کنید.','Phone status access is used to read the cellular technology and active SIMs. Network data stays on this device. System settings also work without permission.'));
  if(state.permission!==0)body+=button('permit',t('درخواست دسترسی','Request permission'));
  body+=button('details',t('مجوزها در تنظیمات گوشی','App permission settings'),false,icon('external'))
 }else if(name==='tile'){
  title=t('دسترسی سریع به HMZ 5G','Quick access to HMZ 5G');
  body=p(t('پنل تنظیمات سریع گوشی را کامل پایین بکشید. روی ویرایش یا آیکون مداد بزنید و کاشی HMZ 5G را به پنل اضافه کنید. لمس کاشی برنامه را باز می‌کند.','Expand Quick Settings, tap Edit or the pencil, then drag HMZ 5G into the active tiles. Tap the tile to open the app.'))+p(t('برای اضافه کردن ویجت، روی فضای خالی صفحهٔ اصلی نگه دارید. از فهرست ویجت‌ها HMZ 5G را انتخاب کنید. لمس هر حالت، صفحهٔ تأیید آن را باز می‌کند.','Long-press an empty space on the home screen and add HMZ 5G from Widgets. Tap a mode to review it in the app.'))+button('close',t('متوجه شدم','Got it'))
 }else if(name==='guide'){
  title=t('راهنمای حالت‌های شبکه','Network mode guide');
  body=Object.values(modes()).map(([a,b,c])=>p('<strong dir="ltr">'+a+' · '+b+'</strong><br>'+c)).join('')+
  p(t('فعال بودن 5G به گوشی، اپراتور و پوشش منطقه بستگی دارد. در شبکهٔ 5G غیرمستقل ممکن است اندروید اتصال اصلی را LTE نشان دهد.','5G depends on the device, carrier and local coverage. Android may report LTE as the primary connection on non-standalone 5G.'))+
  button('mobile',t('بازگشت به حالت خودکار در تنظیمات','Restore automatic mode in settings'),false,icon('external'))
 }else if(name==='apply'){
  reviewSlot=slot();reviewSub=state['subscription'+reviewSlot];reviewMode=cfg.mode;reviewVia=cfg.via;
  if(cfg.via!=='manual'&&state.flight)return sheet('flightWarning');
  if(cfg.via!=='manual'&&state.permission!==0)return sheet('access');
  if(cfg.via!=='manual'&&(slot()==null||!Number.isInteger(reviewSub)))return sheet('sims');
  if(cfg.via==='shizuku'&&(!state.shizuku||state.shPermission!==0))return sheet('via');
  title='<bdi dir="ltr">'+modeName()+'</bdi>';
  const manual=cfg.via==='manual';
  body=p(manual?t('در صفحهٔ اطلاعات تلفن، سیم‌کارت موردنظر را انتخاب کنید. در بخش «نوع شبکهٔ ترجیحی» گزینهٔ زیر را پیدا و انتخاب کنید.','In Phone information, choose your SIM and select this option under Set preferred network type.')+'<br><strong dir="ltr">'+modes()[cfg.mode][1]+'</strong>':
   t('تغییر مستقیم شبکه برای ','Apply to ')+'<bdi dir="ltr">'+simName(slot())+' · '+escapeText(state['sim'+slot()]||'')+'</bdi>'+t(' از طریق ',' using ')+methods()[cfg.via]+t(' انجام شود؟','?'));
  body+='<p class="warn">'+t('محدود کردن شبکه ممکن است تماس یا اینترنت را قطع کند. برای بازیابی، در تنظیمات سیم‌کارت حالت خودکار را انتخاب کنید.','Restricting networks can interrupt calls or data. To recover, choose automatic mode in SIM settings.')+'</p>';
  if(manual)body+=p(t('اگر صفحهٔ اطلاعات تلفن روی گوشی شما بسته باشد، تنظیمات عادی باز می‌شود.','If your phone blocks the testing screen, regular settings will open.'));
  body+=button(manual?'radio':'confirm',manual?t('باز کردن اطلاعات تلفن','Open phone information'):t('تأیید و اعمال','Confirm change'),true,manual?icon('external'):icon('check'));
  body+=button('mobile',t('تنظیمات عادی شبکه','Standard network settings'),false)
 }else if(name==='clear'){
  title=t('شروع دوبارهٔ پایش','Restart monitoring');
  body=p(t('نمودارها و شمارندهٔ این جلسه پاک می‌شوند.','The charts and this session’s counters will be cleared.'))+button('reset',t('شروع دوباره','Restart'));
 }
 $('sheet').innerHTML='<div class="between"><h2 id="modalName">'+title+'</h2><button class="round" data-do="close" aria-label="'+t('بستن','Close')+'">'+icon('close')+'</button></div>'+body;
 $('shade').hidden=false;document.body.style.overflow='hidden';$('shell').setAttribute('inert','');$('nav').setAttribute('inert','');$('sheet').scrollTop=0;
}
function go(k){if(held&&page==='stats'&&k!=='stats'){held=false;prev=null}closeSheet();page=k;window.scrollTo(0,0);render()}
window.goBack=()=>{if(current)closeSheet();else if(page!=='home')go('home');else native('exit')};
document.addEventListener('keydown',e=>{if(e.key==='Escape')window.goBack()});
document.addEventListener('click',e=>{
 if(e.target===$('shade'))return closeSheet();
 const btn=e.target.closest('button[data-do]');if(!btn)return;
 const [k,v]=btn.dataset.do.split('/');
 if(k==='go')return go(v);
 if(k==='apply')poll(false);
 if(k==='close')return closeSheet();
 if(['records','eraseAsk','definitions','units','guide','apply','sims','access','via','interval','language','tile','clear'].includes(k))return sheet(k);
 if(k==='refresh'){
  $('refresh').classList.add('spin');setTimeout(()=>$('refresh').classList.remove('spin'),560);
  poll(false);return notify(t('وضعیت دوباره خوانده شد','Status refreshed'))
 }
 if(k==='confirm'){
  if(current!=='apply'||pending||cfg.via==='manual')return;
  poll(false);
  if(state.flight)return sheet('flightWarning');
  if(reviewSlot!==slot()||state.permission!==0||reviewSub!==state['subscription'+slot()]||reviewMode!==cfg.mode||reviewVia!==cfg.via){closeSheet();notify(t('وضعیت سیم‌کارت تغییر کرد. دوباره انتخاب کنید.','SIM status changed. Please select again.'));return}
  const r=native(cfg.via+'-'+slot()+'-'+cfg.mode,String(reviewSub));
  closeSheet();pending=r==='started'||r==='busy';busyAt=Date.now();
  if(!pending)sheet('notApplied');
  update();return
 }
 if(k==='useManual'){cfg.via='manual';save();render();return sheet('apply')}
 if(k==='hold'){held=!held;prev=null;if(!held)poll();else update();return}
 if(k==='capture'||k==='captureHere'){capture();if(k==='captureHere')sheet('records');return}
 if(k==='remove'){records.splice(Number(v),1);storeRecords();if(page==='settings')render();return sheet('records')}
 if(k==='erase'){records=[];storeRecords();closeSheet();render();notify(t('نمونه‌ها حذف شدند.','Readings deleted.'));return}
 if(k==='report'||k==='share')return openAction(k==='report'?'copy':'share',networkReport());
 if(['internet','wifi','flight','network','telegram','github','usage','sim','mobile','permit','details','launchShizuku','authorize','radio'].includes(k)){
  closeSheet();openAction(k);return
 }
 switch(k){
  case 'reset':reset();poll();break;
  case 'unit':cfg.bytes=v==='byte';break;
  case 'light':cfg.light=!cfg.light;break;
  case 'lang':cfg.lang=v;break;
  case 'every':cfg.interval=Number(v);reset();poll();schedule();break;
  case 'method':cfg.via=v;break;
  case 'slot':cfg.slot=Number(v);reset();poll();break;
  case 'color':cfg.accent=Number(v);break;
  case 'reduce':cfg.reduce=!cfg.reduce;break;
  case 'mode':cfg.mode=v;break;
  default:return
 }
 closeSheet();save();render();
});
function surface(canvas){
 const d=Math.min(2,window.devicePixelRatio||1),w=canvas.clientWidth,h=canvas.clientHeight;
 canvas.width=w*d;canvas.height=h*d;const c=canvas.getContext('2d');c.scale(d,d);return {c,w,h}
}
function drawPlot(id,keys){
 const {c,w,h}=surface($(id)),signal=id==='strength',cap=60;
 const scale=cfg.bytes?1000:125;
 const min=signal?-160:0,max=signal?-30:Math.max(scale,...historyPoints.map(p=>Math.max(p.up||0,p.down||0)))*1.1;
 c.font='11px Space, sans-serif';c.textAlign='left';c.direction='ltr';
 for(let i=0;i<5;i++){
  const y=8+(h-16)*i/4,n=max-(max-min)*i/4;
  c.fillStyle=cfg.light?'#46536a':'#949da7';c.fillText(signal?Math.round(n):n>=scale*1000?(n/(scale*1000)).toFixed(1)+'M':Math.round(n/scale)+'k',0,y+3);
  c.fillStyle=cfg.light?'#dce2e9':'#292e34';c.fillRect(40,y,w-40,1)
 }
 keys.forEach((key,idx)=>{
  const rgb=cfg.light?(idx?'18,77,180':['61,110,5','0,120,125','126,65,191'][cfg.accent]):idx?'149,202,255':colors[cfg.accent],x=i=>41+(w-45)*(cap-historyPoints.length+i)/(cap-1),y=n=>8+(h-16)*(1-Math.max(0,Math.min(1,(n-min)/(max-min))));
  let prev=null,latest=null;
  c.strokeStyle='rgb('+rgb+')';c.lineWidth=2;c.lineJoin='round';
  for(let i=0;i<historyPoints.length;i++){
   const n=historyPoints[i][key];if(n==null){prev=null;continue}
   if(prev!=null){
    const fill=c.createLinearGradient(0,0,0,h);fill.addColorStop(0,'rgba('+rgb+',.18)');fill.addColorStop(1,'rgba('+rgb+',0)');
    c.fillStyle=fill;c.beginPath();c.moveTo(x(i-1),h-7);c.lineTo(x(i-1),y(prev));c.lineTo(x(i),y(n));c.lineTo(x(i),h-7);c.fill();
    c.beginPath();c.moveTo(x(i-1),y(prev));c.lineTo(x(i),y(n));c.stroke();
   }
   prev=n;latest=i;
  }
  if(latest!=null){
   c.fillStyle=c.strokeStyle;c.beginPath();c.arc(x(latest),y(historyPoints[latest][key]),3.3,0,7);c.fill();
  }
 });
 if(!historyPoints.some(p=>keys.some(k=>p[k]!=null))){
  c.fillStyle=cfg.light?'#46536a':'#b9bdc6';c.textAlign='center';c.font='12px Space,Noto,sans-serif';
  c.fillText(signal?t('دادهٔ سیگنال موجود نیست','Signal data unavailable'):t('در انتظار نمونهٔ بعدی','Waiting for samples'),w/2+14,h/2+5)
 }
}
// Draw the decorative signal field separately from measured values.
function wave(){
 cancelAnimationFrame(anim);
 const canvas=$('art');if(!canvas||document.hidden||!active)return;
 const {c,w,h}=surface(canvas),rgb=colors[cfg.accent];
 const top=canvas.parentNode.querySelector('.hero-head').clientHeight;
 const color=a=>'rgba('+rgb+','+a+')';
 const haze=c.createRadialGradient(w*.25,top*.53,0,w*.25,top*.53,w*.38);
 haze.addColorStop(0,color(.18));haze.addColorStop(1,color(0));
 const gradient=c.createLinearGradient(0,0,w*.83,0);
 gradient.addColorStop(0,color(.45));gradient.addColorStop(.31,color(1));gradient.addColorStop(.72,color(.64));gradient.addColorStop(1,color(0));
 let last=-100;
 function frame(time){
  if(time-last<65){anim=requestAnimationFrame(frame);return}
  last=time;c.clearRect(0,0,w,h);c.fillStyle=haze;c.fillRect(0,0,w,top);
  const a=cfg.reduce?0:time*.0006;
  c.fillStyle=color(.14);
  for(let x=14;x<w*.75;x+=15)for(let y=14;y<top;y+=15)c.fillRect(x,y,1,1);
  c.strokeStyle=gradient;
  for(let i=0;i<54;i++){
   const u=i/53,dy=Math.sin(a+u*3)*.035;
   c.beginPath();c.moveTo(-2,top*(.43+.64*u));
   c.bezierCurveTo(w*.18,top*(.35+.8*u+dy),w*(.18+.08*u),top*(.95-1.09*u+dy),w*.4,top*(.65-.22*u+dy));
   c.bezierCurveTo(w*(.53+.09*u),top*(.44-.06*u+dy),w*.53,top*(1.15-.17*u),w*.84,top*(.65+.38*u));
   c.lineWidth=.85;c.globalAlpha=.22+.7*u*u;c.stroke();
  }
  c.globalAlpha=1;
  if(!cfg.reduce&&!document.hidden&&active)anim=requestAnimationFrame(frame)
 }
 frame(0)
}
window.setActive=enabled=>{
 active=enabled;prev=null;
 if(active&&!document.hidden)poll(false);
 schedule();wave()
};
document.addEventListener('visibilitychange',()=>window.setActive(!document.hidden));
window.addEventListener('resize',()=>{wave();update()});
render();poll();schedule();
if(['ir.hmz.radio.lte','ir.hmz.radio.dual','ir.hmz.radio.nr'].includes(state.launch)){
 cfg.mode=state.launch.split('.').pop();render();sheet('apply');
}
