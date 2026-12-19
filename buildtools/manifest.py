"""Generate the binary Android manifest and minimal launcher resource table."""
from dex import p,h,align
from android import PKG,PHONE
from struct import pack
import re
def chunk(tag,header,payload=b''):
 return h(tag,8+len(header))+p(8+len(header)+len(payload))+header+payload
def pool(strings):
 data=b'';indexes=[]
 for s in strings:
  indexes.append(len(data));raw=s.encode('utf-16le')
  data+=h(len(raw)//2)+raw+h(0)
 return chunk(1,p(len(strings),0,0,28+len(strings)*4,0),p(*indexes)+data+bytes(align(len(data))))
names={'theme':0,'label':1,'icon':2,'name':3,'permission':6,'enabled':14,'exported':16,'multiprocess':19,'authorities':24,'launchMode':29,'value':36,'resource':37,'minSdkVersion':0x20c,'versionCode':0x21b,'versionName':0x21c,'targetSdkVersion':0x270,'allowBackup':0x280,'required':0x28e,'supportsRtl':0x3af,'roundIcon':0x52c,'enableOnBackInvokedCallback':0x66c}
names.update(dict(minWidth=0x13f,minHeight=0x140,updatePeriodMillis=0x250,initialLayout=0x251,resizeMode=0x363,widgetCategory=0x3c4,targetCellWidth=0x634,targetCellHeight=0x635,textSize=0x95,textStyle=0x97,textColor=0x98,gravity=0xaf,orientation=0xc4,id=0xd0,background=0xd4,padding=0xd5,layout_width=0xf4,layout_height=0xf5,text=0x14f,layout_weight=0x181,layout_marginEnd=0x3b6))
ns='http://schemas.android.com/apk/res/android'
none=0xffffffff
def ref(x):return (1,x)
def xml(tree):
 st=list(sorted(names,key=names.get));idx=st.index
 def add(s):
  if s not in st:st.append(s)
  return idx(s)
 start=chunk(0x100,p(1,none),p(add('android'),add(ns)))
 def rec(node):
  tag,attrs,*children=node;raw=b''
  for k,val in sorted(attrs.items(),key=lambda i:names.get(i[0],none)):
   if isinstance(val,str):ty,v=3,add(val)
   elif type(val)==bool:ty,v=18,none if val else 0
   elif type(val)==int:ty,v=16,val
   else:ty,v=val
   raw+=p(idx(ns) if k in names else none,add(k),v if ty==3 else none,8+ty*0x1000000,v)
  element=p(none,add(tag))
  return chunk(0x102,p(1,none),element+h(20,20,len(attrs),0,0,0)+raw)+b''.join(map(rec,children))+chunk(0x103,p(1,none),element)
 content=rec(tree)
 end=chunk(0x101,p(1,none),p(idx('android'),idx(ns)))
 return chunk(3,b'',pool(st)+chunk(0x180,b'',p(*(0x1010000+names[k] for k in st[:len(names)])))+start+content+end)
def manifest():
 def name(tag,n):return (tag,{'name':n})
 return xml(('manifest',{'package':PKG,'versionCode':40000,'versionName':'4.0.0'},
  ('uses-sdk',{'minSdkVersion':28,'targetSdkVersion':34}),
  ('uses-feature',{'name':'android.hardware.telephony','required':False}),
  *[name('uses-permission',x) for x in (PHONE,'android.permission.ACCESS_NETWORK_STATE','moe.shizuku.manager.permission.API_V23')],
  ('queries',{},name('package','moe.shizuku.privileged.api')),
  ('application',{'theme':ref(0x0103022e),'label':'HMZ 5G','icon':ref(0x7f010000),'roundIcon':ref(0x7f010000),'allowBackup':False,'supportsRtl':True,'enableOnBackInvokedCallback':False},
   ('activity',{'name':PKG+'.Main','exported':True},
    ('intent-filter',{},name('action','android.intent.action.MAIN'),name('category','android.intent.category.LAUNCHER'))),
   ('service',{'name':PKG+'.Quick','label':'HMZ 5G','icon':ref(0x7f010001),'exported':True,'permission':'android.permission.BIND_QUICK_SETTINGS_TILE'},
    ('intent-filter',{},name('action','android.service.quicksettings.action.QS_TILE'))),
   ('receiver',{'name':PKG+'.Widget','label':'HMZ 5G','exported':False},
    ('intent-filter',{},name('action','android.appwidget.action.APPWIDGET_UPDATE')),
    ('meta-data',{'name':'android.appwidget.provider','resource':ref(0x7f030000)})),
   ('provider',{'name':'rikka.shizuku.ShizukuProvider','authorities':PKG+'.shizuku','multiprocess':False,'enabled':True,'exported':True,'permission':'android.permission.INTERACT_ACROSS_USERS_FULL'}),
   ('meta-data',{'name':'moe.shizuku.client.V3_SUPPORT','value':True})
  )))
def dp(n):return (5,(n<<8)+1)
def widget_info():
 return xml(('appwidget-provider',{'minWidth':dp(220),'minHeight':dp(48),'targetCellWidth':4,'targetCellHeight':1,
  'initialLayout':ref(0x7f020000),'widgetCategory':1,'resizeMode':1,'updatePeriodMillis':0}))
def widget_layout():
 fill=0xffffffff
 def cell(i,s):
  return ('TextView',{'id':ref(0x7f040000+i),'text':s,'layout_width':dp(0),'layout_weight':(4,0x3f800000),
   'layout_height':fill,'layout_marginEnd':dp(4 if i<3 else 0),'textColor':(0x1c,0xff121512 if i==0 else 0xffecf3fa),
   'textSize':(5,(13<<8)+2),'textStyle':1,'gravity':17,'background':(0x1c,0xffcefa65 if i==0 else 0xff22262c)})
 return xml(('LinearLayout',{'orientation':0,'background':(0x1c,0xff101215),'padding':dp(6),'layout_width':fill,
   'layout_height':fill},*(cell(i,s) for i,s in enumerate(['HMZ','4G','5G / 4G','5G SA']))))
def resource_table():
 global_strings=pool(['res/drawable/hmz.png','res/drawable/quick.png','res/layout/widget.xml','res/xml/info.xml'])
 types=pool(['drawable','layout','xml','id']);keys=pool(['hmz','quick','widget','info','main','lte','dual','nr'])
 pkg_header=p(0x7f)+PKG.encode('utf-16le').ljust(256,b'\0')+p(288,4,288+len(types),8,0)
 chunks=b''
 for tid,entries in enumerate([[0,1],[2],[3],[4,5,6,7]],1):
  n=len(entries)
  spec=chunk(0x202,p(tid,n),p(*([0]*n)))
  config=bytearray(64);config[0]=64
  if tid==1:config[14:16]=h(480)
  values=b''.join(h(8,0)+p(i,0x03000008 if tid!=4 else 0x12000008,i if tid!=4 else 0) for i in entries)
  chunks+=spec+chunk(0x201,p(tid,n,20+64+n*4)+config,p(*(16*i for i in range(n)))+values)
 package=chunk(0x200,pkg_header,types+keys+chunks)
 return chunk(2,p(1),global_strings+package)
