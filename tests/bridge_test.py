"""Simulate the generated DEX instructions for the bridge against a fake dual-SIM phone."""
from pathlib import Path
import tempfile,sys,struct,json,zipfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'buildtools'))
from read_dex import Dex
from extract_sdk import size
events=[]
def call(ref,a):
 name=ref.split('->')[1].split('(')[0]
 if name=='<init>':
  if 'Intent;' in ref and len(a)>1:a[0].update(action=a[1],data=a[2] if len(a)>2 else None)
 elif name=='put':a[0][a[1]]=a[2];return a[0]
 elif name=='toString':return json.dumps(a[0])
 elif name in ['equals','contains']:return a[0]==a[1]
 elif name=='valueOf':return str(a[0])
 elif name=='checkSelfPermission':return 0
 elif name=='getSystemService':return a[1]
 elif name=='getActiveNetwork':return 'active'
 elif name=='getNetworkCapabilities':return 'caps'
 elif name=='hasCapability':return a[1]==16
 elif name=='hasTransport':return a[1]==4
 elif name=='getActiveNetworkInfo':return 'mobile'
 elif name=='getDefaultDataSubscriptionId':return 67
 elif name=='getActiveSubscriptionInfoForSimSlotIndex':return {'id':66+a[1]}
 elif name=='getSubscriptionId':return a[0]['id']
 elif name=='getCarrierName':return 'Carrier'+str(a[0]['id'])
 elif name=='getNetworkOperatorName':return 'Network'+str(a[0])
 elif name=='createForSubscriptionId':return a[1]
 elif name=='getDataNetworkType':return 20
 elif name=='getSignalStrength':return 'signal'
 elif name=='getLevel':return 3
 elif name=='getCellSignalStrengths':return ['Lte','Nr']
 elif name=='size':return len(a[0])
 elif name=='get':return a[0][a[1]]
 elif name in ['getRsrp','getSsRsrp']:return -100 if a[0]=='Lte' else -89
 elif name in ['getRsrq','getSsRsrq']:return -12 if a[0]=='Lte' else -11
 elif name in ['getRssnr','getSsSinr']:return 15 if a[0]=='Lte' else 24
 elif name=='getDbm':return -90 if a[0]=='Lte' else -86
 elif name=='getMobileRxBytes':return 9000000000
 elif name=='getMobileTxBytes':return 1200000000
 elif name=='getUrl':return 'file:///android_asset/index.html'
 elif name=='parse':return a[0]
 elif name=='startActivity':events.append(a[1]);return
 elif name=='confirm':events.append(a[1]);return
 elif name=='start':events.append('background job');return
 elif name=='setClassName':a[0]['class']=a[2];return a[0]
 elif name in ['dispatch','open']:return run(name,a)
 elif name=='requestPermissions':events.append(a[1]);return
 else:return 0
def run(method,args):
 k,fl,r,offset=next(entry for entry in dex.defs('Lir/hmz/radio/Bridge;') if '->'+method+'(' in entry[2])
 regs,ins,outs,tries,debug,n=struct.unpack_from('<4HII',dex.dat,offset)
 assert len(args)==ins
 w=struct.unpack_from('<%dH'%n,dex.dat,offset+16);reg=[None]*(regs-ins)+args;pc=0
 for _ in range(1200):
  instruction=w[pc];op=instruction&255;x=instruction>>8;a=x&15;b=x>>4;length=size(w,pc)
  t=w[pc+1] if length>=2 else 0
  rel=t-65536 if t&0x8000 else t
  if op==7:reg[a]=reg[b]
  elif op in (10,11,12):reg[x]=res
  elif op in (15,17):return reg[x]
  elif op==18:reg[a]=b if b<8 else b-16
  elif op==19:reg[x]=rel
  elif op==26:reg[x]=dex.s[t]
  elif op==31:pass
  elif op==32:reg[a]=int(reg[b]+';' in dex.t[t])
  elif op==34:reg[x]={}
  elif op==35:reg[a]=[None]*reg[b]
  elif op==41:length=rel
  elif 50<=op<=61:
   r1,r2=(reg[a],reg[b]) if op<56 else (reg[x],0)
   if [lambda:r1==r2,lambda:r1!=r2,lambda:r1<r2,lambda:r1>=r2,lambda:r1>r2,lambda:r1<=r2][(op-50)%6]():length=rel
  elif op==77:reg[t&255][reg[t>>8]]=reg[x]
  elif op in [82,84]:
   field=dex.fields[t].split('->')[1].split(':')[0]
   if field=='owner':reg[a]=reg[b]['owner']
   elif field.startswith('monitor'):reg[a]={'subscription':66+int(field[-1]),'badge':3+int(field[-1])}
   else:reg[a]=reg[b][field]
  elif op in [89,91]:reg[b][dex.fields[t]]=reg[a]
  elif op==96:reg[x]=35 if 'SDK_INT' in dex.fields[t] else 0
  elif op==103:pass
  elif 110<=op<=114:
   idx=[w[pc+2]>>(j*4)&15 for j in range(4)]+[a]
   res=call(dex.methods[t],[reg[j] for j in idx[:b]])
  elif op==216:reg[x]=reg[t&255]+(t>>8)
  else:raise AssertionError((pc,hex(op)))
  pc+=length
 raise AssertionError('no return')
with tempfile.TemporaryDirectory() as temp:
 dex=Dex(zipfile.ZipFile(sys.argv[1]).extract('classes.dex',temp))
 for selected in [-1,0,1]:
  info=json.loads(run('read',[{'owner':'activity'},selected]))
  assert info['api']==35 and info['permission']==0 and info['lte']==-90 and info['nr']==-86 and info['level']==3 and info['rat']==20
  assert info['defaultSlot']==1 and info['carrier']=='Network'+('66' if selected==0 else '67')
  assert info['validated'] and not info['portal'] and info['vpn']
  assert info['badge0']==3 and info['badge1']==4 and info['subscription0']==66 and info['subscription1']==67
  assert info['lteRsrp']==-100 and info['nrRsrq']==-11 and info['lteSinr']==15 and info['nrSinr']==24
  assert info['rx']==9000000000 and info['tx']==1200000000
 for k,url in [('telegram','https://t.me/hmz_ir'),('github','https://github.com/IAMHamidrrezaa')]:
  assert run('onJsPrompt',[{'owner':'activity'},'web','url',k,'','res'])==1
  assert events.pop()=='ok' and events.pop()['data']==url
 assert run('dispatch',['act','permit',''])=='ok' and events.pop()==['android.permission.READ_PHONE_STATE']
 for method in ('root','shizuku'):
  for slot in (0,1):
   for mode in ('lte','nr','dual'):
    assert run('dispatch',['act',f'{method}-{slot}-{mode}','999'])=='unavailable'
    assert run('dispatch',['act',f'{method}-{slot}-{mode}',str(66+slot)])=='started' and events.pop()=='background job'
 assert run('dispatch',['act','unknown',''])=='unavailable' and not events
 print('PASS: DEX bridge control flow, dual-SIM data, permissions, both URLs, SIM change rejection, 12 switch requests and unknown-action rejection (mock device).')
