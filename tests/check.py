"""Offline signature, archive, manifest, and bytecode consistency checks."""
from pathlib import Path
import tempfile,sys,struct,hashlib,zipfile,base64,re,zlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'buildtools'))
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
from read_dex import Dex,uleb
from extract_sdk import size,linkop
def int4(b,i=0):return struct.unpack_from('<I',b,i)[0]
def int8(b,i=0):return struct.unpack_from('<Q',b,i)[0]
def i32(i):return struct.pack('<I',i)
def blocks(b):
 while b:
  n=int4(b);assert n+4<=len(b)
  yield b[4:4+n];b=b[4+n:]
def one(b):
 x,=blocks(b);return x
def v2(data):
 e=data.rindex(b'PK\x05\x06')
 cd=int4(data,e+16)
 assert data[cd-16:cd]==b'APK Sig Block 42'
 n=int8(data,cd-24);pos=cd-8-n
 assert int8(data,pos)==n and int8(data,pos+8)==n-32 and int4(data,pos+16)==0x7109871a
 signed,sigs,pub=blocks(one(one(data[pos+20:cd-24])))
 digests,certs,attrs=blocks(signed)
 cert=x509.load_der_x509_certificate(one(certs))
 assert cert.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)==pub
 sig=one(sigs);assert int4(sig)==int4(one(digests))==0x103
 cert.public_key().verify(one(sig[4:]),signed,padding.PKCS1v15(),hashes.SHA256())
 chunks=[]
 for block in (data[:pos],data[cd:e],data[e:e+16]+i32(pos)+data[e+20:]):
  for j in range(0,len(block),1<<20):
   piece=block[j:j+(1<<20)]
   chunks.append(hashlib.sha256(bytes([165])+i32(len(piece))+piece).digest())
 assert one(one(digests)[4:])==hashlib.sha256(bytes([90])+i32(len(chunks))+b''.join(chunks)).digest()
 print('APK v2 signer and content digest OK')
 return cert.fingerprint(hashes.SHA256()).hex()
def xml(data):
 assert int4(data,4)==len(data)
 off=8;stack=[]
 while off<len(data):
  kind,header,length=struct.unpack_from('<HHI',data,off)
  assert length%4==0 and length>=header
  if kind==1:
   strings=[]
   for j in range(int4(data,off+8)):
    pos=off+int4(data,off+20)+int4(data,off+header+j*4)
    cnt=struct.unpack_from('<H',data,pos)[0]
    strings.append(data[pos+2:pos+2+cnt*2].decode('utf-16le'))
  if kind==0x102:
   tag=strings[int4(data,off+20)];stack.append(tag)
   attrs={}
   for pos in range(off+36,off+length,20):
    ns,k,raw,ty,val=struct.unpack_from('<IIIII',data,pos)
    attrs[strings[k]]=strings[val] if ty>>24==3 else val
   yield tag,attrs
  if kind==0x103:assert strings[int4(data,off+20)]==stack.pop()
  off+=length
 assert off==len(data) and not stack
def bytecode(file):
 d=Dex(file);data=d.dat
 assert data[12:32]==hashlib.sha1(data[32:]).digest()
 assert int4(data,8)==zlib.adler32(data[12:]) and int4(data,32)==len(data)
 assert d.s==sorted(set(d.s)) and d.t==sorted(set(d.t))
 m=int4(data,52);last=-1;starts=set()
 for j in range(int4(data,m)):
  typ,count,offset=struct.unpack_from('<III',data,m+4+j*12)
  assert typ not in starts and count>0 and last<offset<len(data)
  last=offset;starts.add(typ)
 for cl in d.classes:
  for k,flags,method,off in d.defs(cl):
   if off==0:continue
   assert not off%4
   regs,ins,outs,tries,debug,n=struct.unpack_from('<4HII',data,off)
   assert regs>=ins
   w=struct.unpack_from('<%dH'%n,data,off+16)
   pos=0;labels=set();branches=set()
   while pos<n:
    labels.add(pos)
    op=w[pos]&255;arg=w[pos]>>8;l=size(w,pos)
    ix=linkop(op)
    if ix:
     idx=w[pos+1]
     ref={'t':d.t,'m':d.methods,'f':d.fields,'s':d.s}[ix][idx]
    if op in [0x29,*range(0x32,0x3e)]:branches.add(pos+struct.unpack('<h',struct.pack('<H',w[pos+1]))[0])
    if 0x6e<=op<=0x72:
     num=arg>>4;assert num<=outs
     used=[(w[pos+2]>>(4*j))&15 for j in range(4)]+[arg&15]
     assert all(x<regs for x in used[:num])
    pos+=l
   assert pos==n and branches<=labels,(method,branches-labels)
   if tries:
    loc=(off+16+2*n+3)&~3
    for j in range(tries):
     a,b,h=struct.unpack_from('<IHH',data,loc+j*8)
     assert a in labels and a+b in labels|{n}
     ptr=loc+tries*8+h;num=data[ptr];ptr+=1
     if num&64:num-=128
     for z in range(abs(num)):
      ty,ptr=uleb(data,ptr);addr,ptr=uleb(data,ptr);assert addr in labels and ty<len(d.t)
     if num<=0:
      addr,ptr=uleb(data,ptr);assert addr in labels
 return d
def html(content):
 script=content.split('<script>')[1].split('</script>')[0]
 assert 'sha256-'+base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in content
 assert 'Powered by <strong>HMZ' in content and '@hmz_ir' in content and 'IAMHamidrrezaa' in content
def check(apk):
 data=apk.read_bytes();v2(data)
 with zipfile.ZipFile(apk) as z, tempfile.TemporaryDirectory() as temp:
  assert z.testzip()==None
  for x in z.infolist():
   if not x.compress_type:
    name,extra=struct.unpack_from('<HH',data,x.header_offset+26)
    assert (x.header_offset+30+name+extra)%4==0
   if x.filename.endswith('.xml'):list(xml(z.read(x)))
  manifest=list(xml(z.read('AndroidManifest.xml')))
  assert manifest[0][1]==dict(package='ir.hmz.radio',versionCode=40000,versionName='4.0.0')
  assert dict(minSdkVersion=28,targetSdkVersion=34) in [attrs for tag,attrs in manifest if tag=='uses-sdk']
  assert {x['name'] for k,x in manifest if k=='uses-permission'}=={'android.permission.READ_PHONE_STATE','android.permission.ACCESS_NETWORK_STATE','moe.shizuku.manager.permission.API_V23'}
  arsc=z.read('resources.arsc');assert len(arsc)==int4(arsc,4)
  def chunks(a,b):
   while a<b:
    n=int4(arsc,a+4);assert n>0 and n%4==0;yield int4(arsc,a)&65535,a,n;a+=n
   assert a==b
  (s,_,_),(pkg,a,n)=chunks(12,len(arsc))
  assert s==1 and pkg==0x200
  assert [i for i,*_ in chunks(a+288,a+n)]==[1,1]+[0x202,0x201]*4
  dex,lib=[bytecode(z.extract(k,temp)) for k in ('classes.dex','classes2.dex')]
  for tag,attrs in manifest:
   if tag in ['activity','provider','service','receiver']:
    assert 'L'+attrs['name'].replace('.','/')+';' in set(dex.classes)|set(lib.classes)
  urls=[s for s in dex.s+lib.s if s.startswith('http')]
  assert sorted(urls)==['https://github.com/IAMHamidrrezaa','https://t.me/hmz_ir']
  assert not any('UpdateManager' in s or 'switcher5g' in s for s in dex.s+lib.s)
  html(z.read('assets/index.html').decode());assert b'demoStart' not in z.read('assets/index.html')
  for m in dex.methods:
   if m.startswith(('Lrikka','Lmoe')):assert m in lib.methods or m in [ref for cl in dex.classes for _,_,ref,_ in dex.defs(cl)]
 print('Manifest, archive, DEX structure, links, alignment and HTML integrity OK')
if __name__=='__main__':check(Path(sys.argv[1]))
