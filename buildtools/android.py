"""Android shell and telephony implementation, expressed with dex.Code.
All strings supplied to privileged APIs are compile-time constants.
"""
from dex import File,Code
PKG='ir.hmz.radio'
UI='Lir/hmz/radio/Main;'
Bridge='Lir/hmz/radio/Bridge;'
Guard='Lir/hmz/radio/Guard;'
Job='Lrikka/shizuku/HmzNetworkChange;'
Tile='Lir/hmz/radio/Quick;'
A='Landroid/app/Activity;'
W='Landroid/webkit/WebView;'
WC='Landroid/webkit/WebChromeClient;'
Client='Landroid/webkit/WebViewClient;'
Set='Landroid/webkit/WebSettings;'
View='Landroid/view/View;'
Win='Landroid/view/Window;'
Ctx='Landroid/content/Context;'
Intent='Landroid/content/Intent;'
Obj='Ljava/lang/Object;'
Str='Ljava/lang/String;'
arr='['+Str
JS='Lorg/json/JSONObject;'
TM='Landroid/telephony/TelephonyManager;'
SM='Landroid/telephony/SubscriptionManager;'
SI='Landroid/telephony/SubscriptionInfo;'
Sh='Lrikka/shizuku/Shizuku;'
Ts='Landroid/service/quicksettings/TileService;'
SDK='Landroid/os/Build$VERSION;->SDK_INT:I'
PHONE='android.permission.READ_PHONE_STATE'
HOME='file:///android_asset/index.html'
owner=Bridge+'->owner:'+UI
web=UI+'->web:'+W
result=Job+'->result:I'
command=Job+'->command:'+Str
isRoot=Job+'->isRoot:I'
Runnable='Ljava/lang/Runnable;'
Listener='Lir/hmz/radio/Display;'
PS='Landroid/telephony/PhoneStateListener;'
Info='Landroid/telephony/TelephonyDisplayInfo;'
live=Listener+'->badge:I'
sub=Listener+'->subscription:I'
handle=Listener+'->manager:'+TM
def record(i):return UI+'->monitor'+str(i)+':'+Listener

def observe(d):
 # Keep each badge tied to a specific subscription. Listen only in the foreground.
 d.define(Listener,PS);ctor(d,Listener,PS)
 for field in (live,sub,handle):d.member(Listener,1,field,0x41)
 b=Code(d,Listener,'onDisplayInfoChanged('+Info+')V')
 b.call('v',Info+'->getOverrideNetworkType()I',[15],0)
 b.field(0x59,live,0,14);b.ret()
 for i in [0,1]:
  d.member(UI,1,record(i),0x41)
  b=Code(d,UI,'observe'+str(i)+'(Z)V')
  b.field(0x60,SDK,0);b.const(1,30);b.test('lt',0,'done',1)
  b.label('start')
  b.field(0x54,record(i),2,14);b.test('eq',2,'create')
  b.field(0x54,handle,3,2);b.const(4,0);b.field(0x5b,record(i),4,14)
  b.call('v',TM+'->listen('+PS+'I)V',[3,2,4])
  b.label('create');b.test('eq',15,'done')
  b.string(1,PHONE);b.call('v',Ctx+'->checkSelfPermission('+Str+')I',[14,1],2);b.test('ne',2,'done')
  b.string(1,'telephony_subscription_service');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[14,1],2);b.cast(2,SM)
  b.const(3,i);b.call('v',SM+'->getActiveSubscriptionInfoForSimSlotIndex(I)'+SI,[2,3],4);b.test('eq',4,'done')
  b.call('v',SI+'->getSubscriptionId()I',[4],5)
  b.string(1,'phone');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[14,1],6);b.cast(6,TM)
  b.call('v',TM+'->createForSubscriptionId(I)'+TM,[6,5],7)
  b.new(8,Listener);b.field(0x59,sub,5,8);b.field(0x5b,handle,7,8)
  b.const(9,0x100000);b.call('v',TM+'->listen('+PS+'I)V',[7,8,9])
  b.field(0x5b,record(i),8,14)
  b.label('done');b.ret()
  b.catch('bad');b.ret();b.protect('start','done','bad')
 b=Code(d,UI,'onRequestPermissionsResult(I[Ljava/lang/String;[I)V')
 b.call('u',A+'->onRequestPermissionsResult(I[Ljava/lang/String;[I)V',[12,13,14,15])
 b.const(0,1)
 for i in [0,1]:b.call('v',UI+'->observe'+str(i)+'(Z)V',[12,0])
 b.field(0x54,web,1,12);b.test('eq',1,'done')
 b.const(2,0);b.string(3,'if(window.poll)window.poll(false)')
 b.call('v',W+'->evaluateJavascript('+Str+'Landroid/webkit/ValueCallback;)V',[1,3,2])
 b.label('done');b.ret()

def ctor(d,t,s,ctx=False):
 b=Code(d,t,'<init>('+(UI if ctx else '')+')V',0x10001)
 b.call('d',s+'-><init>()V',[b.this])
 if ctx:b.field(0x5b,owner,15,14)
 b.ret()

def activity(d):
 d.define(UI,A);ctor(d,UI,A);d.member(UI,1,web,2)
 d.define(Guard,Client);ctor(d,Guard,Client)
 for arg in (Str,'Landroid/webkit/WebResourceRequest;'):
  b=Code(d,Guard,'shouldOverrideUrlLoading('+W+arg+')Z')
  b.const(0,1);b.ret(0)
 d.define(Bridge,WC);ctor(d,Bridge,WC,True);d.member(Bridge,1,owner,2)
 b=Code(d,UI,'onCreate(Landroid/os/Bundle;)V',4)
 b.call('u',A+'->onCreate(Landroid/os/Bundle;)V',[14,15])
 b.call('v',A+'->getWindow()'+Win,[14],0);b.const(1,0xff0a0c0f)
 for bar in ('Status','Navigation'):b.call('v',Win+'->set'+bar+'BarColor(I)V',[0,1])
 b.new(0,W,Ctx,[14]);b.field(0x5b,web,0,14)
 b.call('v',View+'->setBackgroundColor(I)V',[0,1])
 b.const(1,2);b.call('v',View+'->setOverScrollMode(I)V',[0,1])
 b.call('v',W+'->getSettings()'+Set,[0],1)
 b.const(2,1);b.const(3,0)
 for prop,value in [('JavaScriptEnabled',2),('DomStorageEnabled',2),('BlockNetworkLoads',2),('AllowFileAccess',3),('AllowContentAccess',3),('AllowFileAccessFromFileURLs',3),('AllowUniversalAccessFromFileURLs',3),('JavaScriptCanOpenWindowsAutomatically',3)]:
  b.call('v',Set+'->set'+prop+'(Z)V',[1,value])
 b.new(4,Guard);b.call('v',W+'->setWebViewClient('+Client+')V',[0,4])
 b.new(4,Bridge,UI,[14]);b.call('v',W+'->setWebChromeClient('+WC+')V',[0,4])
 b.string(5,'Radio');b.call('v',W+'->addJavascriptInterface('+Obj+Str+')V',[0,4,5])
 b.call('v',A+'->setContentView('+View+')V',[14,0])
 b.string(1,HOME);b.call('v',W+'->loadUrl('+Str+')V',[0,1]);b.ret()
 b=Code(d,UI,'onBackPressed()V')
 b.field(0x54,web,0,15);b.string(1,'if(window.goBack)window.goBack();else prompt("exit")')
 b.const(2,0);b.call('v',W+'->evaluateJavascript('+Str+'Landroid/webkit/ValueCallback;)V',[0,1,2]);b.ret()
 for method in ('onPause','onResume'):
  b=Code(d,UI,method+'()V',4);b.call('u',A+'->'+method+'()V',[15])
  b.const(1,int(method=='onResume'))
  for i in [0,1]:b.call('v',UI+'->observe'+str(i)+'(Z)V',[15,1])
  b.field(0x54,web,0,15);b.call('v',W+'->'+method+'()V',[0])
  b.string(1,'if(window.setActive)window.setActive('+('true' if method=='onResume' else 'false')+')')
  b.const(2,0);b.call('v',W+'->evaluateJavascript('+Str+'Landroid/webkit/ValueCallback;)V',[0,1,2]);b.ret()
 b=Code(d,UI,'onDestroy()V',4)
 b.field(0x54,web,0,15);b.test('eq',0,'done')
 b.string(1,'Radio');b.call('v',W+'->removeJavascriptInterface('+Str+')V',[0,1])
 b.call('v',W+'->stopLoading()V',[0])
 b.call('v',View+'->getParent()Landroid/view/ViewParent;',[0],1)
 b.typeop(0x20,2+16,'Landroid/view/ViewGroup;');b.test('eq',2,'destroy')
 b.cast(1,'Landroid/view/ViewGroup;');b.call('v','Landroid/view/ViewGroup;->removeView('+View+')V',[1,0])
 b.label('destroy');b.call('v',W+'->destroy()V',[0])
 b.label('done');b.call('u',A+'->onDestroy()V',[15]);b.ret()

def telemetry(d):
 sig='read(I)'+Str
 d.use('t','Landroid/webkit/JavascriptInterface;');d.bridges[Bridge]=Bridge+'->'+sig
 b=Code(d,Bridge,sig)
 b.field(0x54,owner,13,14);b.new(0,JS)
 def put(name,r,t='I'):
  b.string(1,name)
  b.call('v',JS+'->put('+Str+t+')'+JS,[0,1,r]+([r+1] if t=='J' else []))
 def step(key):
  b.label(key);b.protect(key,key+'End',key+'Error')
 def end(key):
  b.label(key+'End');b.go(key+'Done');b.catch(key+'Error',1);b.label(key+'Done')
 b.field(0x60,SDK,12);put('api',12)
 b.field(0x60,result,2);put('result',2)
 step('launch')
 b.call('v',A+'->getIntent()'+Intent,[13],2)
 b.call('v',Intent+'->getAction()'+Str,[2],3);put('launch',3,Obj)
 end('launch')
 step('perm')
 b.string(2,PHONE);b.call('v',Ctx+'->checkSelfPermission('+Str+')I',[13,2],3);put('permission',3)
 b.call('v',Ctx+'->getContentResolver()Landroid/content/ContentResolver;',[13],3)
 b.string(2,'airplane_mode_on');b.const(4,0)
 b.call('s','Landroid/provider/Settings$Global;->getInt(Landroid/content/ContentResolver;'+Str+'I)I',[3,2,4],5);put('flight',5)
 end('perm')
 step('traffic')
 for fn,key in [('getMobileRxBytes','rx'),('getMobileTxBytes','tx')]:
  b.call('s','Landroid/net/TrafficStats;->'+fn+'()J',[],2);put(key,2,'J')
 cm='Landroid/net/ConnectivityManager;';ni='Landroid/net/NetworkInfo;'
 b.string(1,'connectivity');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,1],2);b.cast(2,cm)
 b.call('v',cm+'->getActiveNetworkInfo()'+ni,[2],3)
 b.const(4,-1);b.test('eq',3,'offline')
 b.call('v',ni+'->getType()I',[3],4);b.label('offline');put('transport',4)
 end('traffic')
 step('net')
 network='Landroid/net/Network;';caps='Landroid/net/NetworkCapabilities;'
 b.string(1,'connectivity');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,1],2);b.cast(2,cm)
 b.call('v',cm+'->isActiveNetworkMetered()Z',[2],3);put('metered',3,'Z')
 b.call('v',cm+'->getActiveNetwork()'+network,[2],3);b.test('eq',3,'netEnd')
 b.call('v',cm+'->getNetworkCapabilities('+network+')'+caps,[2,3],4);b.test('eq',4,'netEnd')
 for no,k in [(16,'validated'),(17,'portal')]:
  b.const(3,no);b.call('v',caps+'->hasCapability(I)Z',[4,3],5);put(k,5,'Z')
 b.const(3,4);b.call('v',caps+'->hasTransport(I)Z',[4,3],5);put('vpn',5,'Z')
 end('net')
 step('shizuku')
 b.call('s',Sh+'->pingBinder()Z',[],2);put('shizuku',2)
 b.test('eq',2,'shizukuEnd')
 b.call('s',Sh+'->checkSelfPermission()I',[],2);put('shPermission',2)
 end('shizuku')
 b.const(11,0);step('phone')
 b.string(1,'phone');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,1],10);b.cast(10,TM);b.op(0xab07)
 b.call('s',SM+'->getDefaultDataSubscriptionId()I',[],9)
 b.string(1,'telephony_subscription_service');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,1],8);b.cast(8,SM)
 for slot in (0,1):
  label='sim'+str(slot);b.const(5,slot)
  b.call('v',SM+'->getActiveSubscriptionInfoForSimSlotIndex(I)'+SI,[8,5],4)
  b.test('eq',4,label+'End')
  b.call('v',SI+'->getSubscriptionId()I',[4],6)
  b.field(0x54,record(slot),7,13);b.test('eq',7,label+'NoBadge')
  b.field(0x52,sub,10,7);b.test('ne',10,label+'NoBadge',6)
  b.field(0x52,live,10,7);put('badge'+str(slot),10)
  b.label(label+'NoBadge')
  put('subscription'+str(slot),6)
  b.test('ne',6,label+'NotDefault',9);put('defaultSlot',5);b.label(label+'NotDefault')
  b.call('v',SI+'->getCarrierName()Ljava/lang/CharSequence;',[4],3)
  b.call('s',Str+'->valueOf('+Obj+')'+Str,[3],3);put(label,3,Obj)
  b.test('ne',15,label+'End',5)
  b.call('v',TM+'->createForSubscriptionId(I)'+TM,[11,6],11);put('selected',5)
  b.label(label+'End')
 b.test('ge',15,'phoneEnd')
 b.test('lt',9,'phoneEnd')
 b.call('v',TM+'->createForSubscriptionId(I)'+TM,[11,9],11)
 end('phone')
 for m,t,k in [('getNetworkOperatorName',Str,'carrier'),('getNetworkCountryIso',Str,'country'),('isNetworkRoaming','Z','roam'),('getSimState','I','simState'),('getDataNetworkType','I','rat'),('getDataState','I','dataState')]:
  step(k);b.call('v',TM+'->'+m+'()'+t,[11],2);put(k,2,Obj if t==Str else t);end(k)
 ss='Landroid/telephony/SignalStrength;';lst='Ljava/util/List;';cell='Landroid/telephony/CellSignalStrength;'
 step('signal')
 b.call('v',TM+'->getSignalStrength()'+ss,[11],2)
 b.test('eq',2,'signalEnd')
 b.call('v',ss+'->getLevel()I',[2],3);put('level',3)
 b.const(3,29);b.test('lt',12,'signalEnd',3)
 b.call('v',ss+'->getCellSignalStrengths()'+lst,[2],4)
 b.call('i',lst+'->size()I',[4],5);b.const(6,0)
 b.label('cellLoop');b.test('ge',6,'signalEnd',5)
 b.call('i',lst+'->get(I)'+Obj,[4,6],7);b.cast(7,cell)
 b.call('v',cell+'->getDbm()I',[7],8)
 b.test('ne',6,'moreCells');put('dbm',8);b.label('moreCells')
 for ty,key in [('Nr','nr'),('Lte','lte')]:
  b.typeop(0x20,9+16*7,'Landroid/telephony/CellSignalStrength'+ty+';')
  b.test('eq',9,'skip'+ty);put(key,8)
  celltype='Landroid/telephony/CellSignalStrength'+ty+';'
  b.op(0x7a07);b.cast(10,celltype)
  attrs=['getSsRsrp','getSsRsrq','getSsSinr'] if ty=='Nr' else ['getRsrp','getRsrq','getRssnr']
  for method,measure in zip(attrs,['Rsrp','Rsrq','Sinr']):
   b.call('v',celltype+'->'+method+'()I',[10],9);put(key+measure,9)
  b.label('skip'+ty)
 b.op(0x06d8,0x0106);b.go('cellLoop')
 end('signal')
 b.call('v',JS+'->toString()'+Str,[0],2);b.ret(2)

def routes(d):
 # Only the bundled top-level document can invoke a user action.
 prompt='Landroid/webkit/JsPromptResult;'
 b=Code(d,Bridge,'onJsPrompt('+W+Str*3+prompt+')Z')
 b.label('start')
 b.call('v',W+'->getUrl()'+Str,[11],12)
 b.string(0,HOME);b.call('v',Str+'->equals('+Obj+')Z',[0,12],1)
 b.test('eq',1,'error')
 b.field(0x54,owner,2,10)
 b.call('s',Bridge+'->dispatch('+UI+Str+Str+')'+Str,[2,13,14],3)
 b.label('end');b.go('finish')
 b.catch('bad');b.label('error');b.string(3,'error')
 b.label('finish');b.call('v',prompt+'->confirm('+Str+')V',[15,3])
 b.const(1,1);b.ret(1);b.protect('start','end','bad')
 b=Code(d,Bridge,'open('+UI+Intent+')Z',9)
 b.label('try');b.call('v',A+'->startActivity('+Intent+')V',[14,15])
 b.const(0,1);b.ret(0);b.catch('fail');b.const(0,0);b.ret(0);b.protect('try','fail','fail')
 b=Code(d,Bridge,'dispatch('+UI+Str+Str+')'+Str,9)
 def route(action):
  nxt='next'+action
  b.string(0,action);b.call('v',Str+'->equals('+Obj+')Z',[0,14],1)
  b.test('eq',1,nxt)
  return nxt
 def answer(text='ok'):
  b.string(0,text);b.ret(0)
 def launch(success='ok',fallback=False):
  b.call('s',Bridge+'->open('+UI+Intent+')Z',[13,2],3)
  if fallback:
   b.test('eq',3,fallback);answer(success);b.label(fallback)
  else:b.test('eq',3,'unavailable');answer(success)
 def array(r,items):
  b.const(7,len(items));b.typeop(0x23,r+16*7,arr)
  for i,s in enumerate(items):
   b.const(7,i);b.string(8,s);b.op(0x084d,r+256*7)
 next_=route('exit');b.call('v',A+'->finish()V',[13]);answer();b.label(next_)
 next_=route('permit');array(2,[PHONE]);b.const(1,44)
 b.call('v',A+'->requestPermissions('+arr+'I)V',[13,2,1]);answer();b.label(next_)
 next_=route('authorize')
 b.call('s',Sh+'->pingBinder()Z',[],1);b.test('eq',1,'unavailable')
 b.const(1,31);b.call('s',Sh+'->requestPermission(I)V',[1]);answer();b.label(next_)
 next_=route('launchShizuku')
 pm='Landroid/content/pm/PackageManager;'
 b.call('v',Ctx+'->getPackageManager()'+pm,[13],1)
 b.string(3,'moe.shizuku.privileged.api')
 b.call('v',pm+'->getLaunchIntentForPackage('+Str+')'+Intent,[1,3],2)
 b.test('eq',2,'unavailable');launch();b.label(next_)
 next_=route('share')
 b.string(1,'android.intent.action.SEND');b.new(2,Intent,Str,[1])
 b.string(1,'text/plain');b.call('v',Intent+'->setType('+Str+')'+Intent,[2,1])
 b.string(1,'android.intent.extra.TEXT')
 b.call('v',Intent+'->putExtra('+Str+Str+')'+Intent,[2,1,15])
 b.string(1,'HMZ 5G');b.call('s',Intent+'->createChooser('+Intent+'Ljava/lang/CharSequence;)'+Intent,[2,1],2)
 launch();b.label(next_)
 next_=route('copy')
 clip='Landroid/content/ClipData;';manager='Landroid/content/ClipboardManager;'
 b.string(1,'clipboard');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,1],2);b.cast(2,manager)
 b.string(1,'HMZ 5G');b.call('s',clip+'->newPlainText(Ljava/lang/CharSequence;Ljava/lang/CharSequence;)'+clip,[1,15],3)
 b.call('v',manager+'->setPrimaryClip('+clip+')V',[2,3]);answer();b.label(next_)
 for key,url in [('telegram','https://t.me/hmz_ir'),('github','https://github.com/IAMHamidrrezaa'),('details','package:'+PKG)]:
  next_=route(key);b.string(1,url);uri='Landroid/net/Uri;'
  b.call('s',uri+'->parse('+Str+')'+uri,[1],3)
  b.string(1,'android.settings.APPLICATION_DETAILS_SETTINGS' if key=='details' else 'android.intent.action.VIEW')
  b.new(2,Intent,Str+uri,[1,3]);launch();b.label(next_)
 next_=route('radio')
 for i,(pkg,cl) in enumerate([('com.android.phone','RadioInfo'),('com.android.settings','RadioInfo'),('com.android.phone','settings.RadioInfo'),('com.android.settings','Settings$RadioInfoActivity'),('com.android.settings','TestingSettings'),('com.android.settings','Settings$TestingSettingsActivity')]):
  b.string(1,'android.intent.action.MAIN');b.new(2,Intent,Str,[1])
  b.string(3,pkg);b.string(4,pkg+'.'+cl)
  b.call('v',Intent+'->setClassName('+Str+Str+')'+Intent,[2,3,4])
  launch('testing' if i>3 else 'ok','fallback'+str(i))
 b.go('mobile');b.label(next_)
 for key,act in [('usage','DATA_USAGE_SETTINGS'),('sim','WIRELESS_SETTINGS'),('internet','panel.action.INTERNET_CONNECTIVITY'),('network','NETWORK_OPERATOR_SETTINGS'),('flight','AIRPLANE_MODE_SETTINGS'),('wifi','WIFI_SETTINGS')]:
  next_=route(key);b.string(1,'android.settings.'+act);b.new(2,Intent,Str,[1])
  b.call('s',Bridge+'->open('+UI+Intent+')Z',[13,2],3)
  b.test('eq',3,'mobile');answer();b.label(next_)
 next_=route('mobile');b.label('mobile')
 for i,action in enumerate(['android.settings.DATA_ROAMING_SETTINGS','android.settings.WIRELESS_SETTINGS','android.settings.SETTINGS']):
  b.string(1,action);b.new(2,Intent,Str,[1]);launch('settings','alt'+str(i))
 b.go('unavailable');b.label(next_)
 # Direct changes only for the two enumerated slots and three enumerated masks.
 for service in ('root','shizuku'):
  for slot in (0,1):
   for profile,bits in [('lte',4096),('dual',524288|4096),('nr',524288)]:
    next_=route(f'{service}-{slot}-{profile}')
    b.const(3,slot)
    b.string(2,f'/system/bin/cmd phone set-allowed-network-types-for-users -s {slot} {bits:b}')
    b.const(4,int(service=='root'));b.go('switch');b.label(next_)
 b.go('unavailable')
 b.label('switch')
 b.field(0x60,result,1);b.const(0,1);b.test('eq',1,'busy',0)
 b.string(0,'telephony_subscription_service');b.call('v',Ctx+'->getSystemService('+Str+')'+Obj,[13,0],5);b.cast(5,SM)
 b.call('v',SM+'->getActiveSubscriptionInfoForSimSlotIndex(I)'+SI,[5,3],6);b.test('eq',6,'unavailable')
 b.call('v',SI+'->getSubscriptionId()I',[6],7)
 b.call('s',Str+'->valueOf(I)'+Str,[7],8)
 b.call('v',Str+'->equals('+Obj+')Z',[8,15],9);b.test('eq',9,'unavailable')
 b.new(5,Job);b.field(0x5b,command,2,5);b.field(0x59,isRoot,4,5)
 thread='Ljava/lang/Thread;'
 b.new(6,thread,Runnable,[5]);b.const(0,1);b.field(0x67,result,0)
 b.call('v',thread+'->start()V',[6]);answer('started')
 b.label('busy');answer('busy')
 b.label('unavailable');answer('unavailable')

def job(d):
 d.define(Job,interfaces=[Runnable]);ctor(d,Job,Obj)
 d.member(Job,0,result,0x49);d.member(Job,1,command,1);d.member(Job,1,isRoot,1)
 b=Code(d,Job,'run()V')
 b.label('start')
 b.field(0x54,command,1,15);b.field(0x52,isRoot,2,15)
 b.test('eq',2,'sh')
 b.const(0,3);b.typeop(0x23,3,arr)
 for i,x in enumerate(('su','-c',None)):
  b.const(4,i)
  if x:b.string(5,x)
  b.op(0x4d+256*(5 if x else 1),0x0403)
 rt='Ljava/lang/Runtime;';process='Ljava/lang/Process;'
 b.call('s',rt+'->getRuntime()'+rt,[],2)
 b.call('v',rt+'->exec('+arr+')'+process,[2,3],6)
 b.go('wait')
 b.label('sh')
 b.call('s',Sh+'->checkSelfPermission()I',[],2);b.test('ne',2,'failed')
 ib='Landroid/os/IBinder;';ss='Lmoe/shizuku/server/IShizukuService;';rp='Lmoe/shizuku/server/IRemoteProcess;'
 b.call('s',Sh+'->getBinder()'+ib,[],2)
 b.call('s',ss[:-1]+'$Stub;->asInterface('+ib+')'+ss,[2],3)
 b.string(4,' ');b.call('v',Str+'->split('+Str+')'+arr,[1,4],5)
 b.const(4,0);b.call('i',ss+'->newProcess('+arr+arr+Str+')'+rp,[3,5,4,4],7)
 # This class is in the SDK namespace to call its package-visible constructor.
 b.new(6,'Lrikka/shizuku/ShizukuRemoteProcess;',rp,[7])
 b.label('wait')
 unit='Ljava/util/concurrent/TimeUnit;'
 b.field(0x62,unit+'->SECONDS:'+unit,2)
 b.op(0x0316,25)
 # The remote implementation supplies waitForTimeout, root uses java.lang.Process.
 b.field(0x52,isRoot,8,15);b.test('eq',8,'waitRemote')
 b.call('v',process+'->waitFor(J'+unit+')Z',[6,3,4,2],5);b.go('check')
 b.label('waitRemote');b.cast(6,'Lrikka/shizuku/ShizukuRemoteProcess;')
 b.call('v','Lrikka/shizuku/ShizukuRemoteProcess;->waitForTimeout(J'+unit+')Z',[6,3,4,2],5)
 b.label('check');b.test('ne',5,'finished')
 b.call('v',process+'->destroy()V',[6]);b.go('failed')
 b.label('finished')
 b.call('v',process+'->exitValue()I',[6],2);b.test('ne',2,'failed')
 stream='Ljava/io/InputStream;';reader='Ljava/io/InputStreamReader;';buffer='Ljava/io/BufferedReader;'
 b.call('v',process+'->getInputStream()'+stream,[6],2)
 b.new(3,reader,stream,[2]);b.new(4,buffer,'Ljava/io/Reader;',[3])
 b.call('v',buffer+'->readLine()'+Str,[4],5)
 b.call('v',buffer+'->close()V',[4]);b.test('eq',5,'failed')
 b.string(0,'set-allowed-network-types-for-users completed')
 b.call('v',Str+'->contains(Ljava/lang/CharSequence;)Z',[5,0],3);b.test('eq',3,'failed')
 b.const(1,2);b.field(0x67,result,1);b.ret()
 b.catch('exception');b.label('failed');b.const(1,3);b.field(0x67,result,1);b.ret()
 b.protect('start','exception','exception')

def tile(d):
 d.define(Tile,Ts);ctor(d,Tile,Ts)
 b=Code(d,Tile,'onClick()V')
 b.new(0,Intent);b.string(1,PKG);b.string(2,PKG+'.Main')
 b.call('v',Intent+'->setClassName('+Str+Str+')'+Intent,[0,1,2])
 b.const(1,0x14000000);b.call('v',Intent+'->addFlags(I)'+Intent,[0,1])
 b.field(0x60,SDK,2);b.const(3,34);b.test('lt',2,'legacy',3)
 pi='Landroid/app/PendingIntent;'
 b.const(1,10);b.const(2,0x0c000000)
 b.call('s',pi+'->getActivity('+Ctx+'I'+Intent+'I)'+pi,[15,1,0,2],4)
 b.call('v',Ts+'->startActivityAndCollapse('+pi+')V',[15,4]);b.ret()
 b.label('legacy');b.call('v',Ts+'->startActivityAndCollapse('+Intent+')V',[15,0]);b.ret()

def widget(d):
 provider='Landroid/appwidget/AppWidgetProvider;'
 manager='Landroid/appwidget/AppWidgetManager;'
 t='Lir/hmz/radio/Widget;';views='Landroid/widget/RemoteViews;'
 pi='Landroid/app/PendingIntent;'
 d.define(t,provider);ctor(d,t,provider)
 b=Code(d,t,'onUpdate('+Ctx+manager+'[I)V')
 b.string(1,PKG);b.const(2,0x7f020000)
 b.new(0,views,Str+'I',[1,2])
 for i,action in enumerate(['main','lte','dual','nr']):
  b.string(2,PKG+'.'+action);b.new(3,Intent,Str,[2])
  b.string(2,PKG+'.Main')
  b.call('v',Intent+'->setClassName('+Str+Str+')'+Intent,[3,1,2])
  b.const(2,0x14000000);b.call('v',Intent+'->addFlags(I)'+Intent,[3,2])
  b.const(2,i+1);b.const(4,0x0c000000)
  b.call('s',pi+'->getActivity('+Ctx+'I'+Intent+'I)'+pi,[13,2,3,4],5)
  b.const(2,0x7f040000+i)
  b.call('v',views+'->setOnClickPendingIntent(I'+pi+')V',[0,2,5])
 b.call('v',manager+'->updateAppWidget([I'+views+')V',[14,15,0]);b.ret()

def build():
 d=File()
 for part in (activity,observe,telemetry,routes,job,tile,widget):part(d)
 return d.build()
if __name__=='__main__':print(len(build()))
