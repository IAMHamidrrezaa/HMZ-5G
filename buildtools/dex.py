"""Small deterministic DEX writer. Instruction offsets are expressed in 16-bit words."""
from struct import pack,pack_into,unpack_from,unpack
import re,hashlib,zlib
def p(*items):return pack('<%dI'%len(items),*items)
def h(*items):return pack('<%dH'%len(items),*items)
def align(x):return (-x)%4
def u(x):
 assert x>=0
 return bytes([(x&127)|(128 if x>127 else 0)])+(u(x>>7) if x>127 else b'')
def types(params):return tuple(re.findall(r'\[*(?:L[^;]+;|[ZBSCIJFD])',params))
def proto(q):
 a,b=q[1:].split(')')
 assert ''.join(types(a))==a
 return b,types(a)
def mparts(ref):
 c,part=ref.split('->')
 n,q=part.split('(')
 return c,n,'('+q
def fparts(ref):
 c,part=ref.split('->')
 n,t=part.split(':')
 return c,n,t
def short(q):
 r,args=proto(q)
 return ''.join('L' if t[0] in 'L[' else t for t in (r,*args))
def utf(s):
 b=s.encode('utf-16le','surrogatepass')
 return unpack('<%dH'%(len(b)//2),b)
def mutf(s):
 return u(len(utf(s)))+s.encode().replace(b'\0',b'\xc0\x80')+b'\0'
class File:
 def __init__(self):
  self.syms={k:set() for k in 'stqfm'}
  self.classes={};self.bridges={}
 def use(self,k,x):
  if x in self.syms[k]:return
  self.syms[k].add(x)
  if k=='t':self.use('s',x)
  if k=='q':
   self.use('s',short(x))
   r,ts=proto(x)
   for t in (r,*ts):self.use('t',t)
  if k in 'fm':
   c,n,a=(fparts if k=='f' else mparts)(x)
   self.use('s',n); self.use('t',c);self.use('q' if k=='m' else 't',a)
 def define(self,c,parent='Ljava/lang/Object;',flags=1,interfaces=()):
  for n in (c,parent,*interfaces):self.use('t',n)
  self.classes[c]=(parent,flags,tuple(interfaces),[[],[],[],[]],[])
 def member(self,c,kind,ref,flags,code=None):
  self.use('f' if kind<2 else 'm',ref)
  self.classes[c][3][kind].append((ref,flags,code))
 def build(self):
  # Sort all IDs according to the DEX ordering rules.
  ids={}
  def assign(k,key):
   ids[k]={x:i for i,x in enumerate(sorted(self.syms[k],key=key))}
   return ids[k]
  S=assign('s',utf);T=assign('t',S.get)
  Q=assign('q',lambda q:(T[proto(q)[0]],tuple(T[t] for t in proto(q)[1])))
  def fkey(x):
   c,n,t=fparts(x);return T[c],S[n],T[t]
  def mkey(x):
   c,n,q=mparts(x);return T[c],S[n],Q[q]
  F=assign('f',fkey); M=assign('m',mkey)
  C=[]
  def add(n):
   if n not in self.classes or n in C:return
   par,_,ifs,_,_=self.classes[n]
   for t in (par,*ifs):add(t)
   C.append(n)
  for n in sorted(self.classes,key=T.get):add(n)
  toc=[(0,1,0)];start=112;heads=[]
  for i,(l,size) in enumerate([(S,4),(T,4),(Q,12),(F,8),(M,8),(C,32)],1):
   heads.extend([len(l),start if l else 0])
   if l:toc.append((i,len(l),start))
   start+=len(l)*size
  data=bytearray()
  def off():return len(data)+start
  def pad():data.extend(b'\0'*align(off()))
  def item(kind,blob,padded=False):
   if padded:pad()
   pos=off()
   if toc[-1][0]==kind:toc[-1]=(kind,toc[-1][1]+1,toc[-1][2])
   else:toc.append((kind,1,pos))
   data.extend(blob)
   return pos
  strings=[item(0x2002,mutf(s)) for s in S]
  lists={():0}
  for ts in [proto(q)[1] for q in Q]+[self.classes[n][2] for n in C]:
   if ts not in lists:lists[ts]=item(0x1001,p(len(ts))+h(*(T[t] for t in ts)),True)
  annotations={}
  if self.bridges:
   ann=item(0x2004,b'\x01'+u(T['Landroid/webkit/JavascriptInterface;'])+u(0))
   aset=item(0x1003,p(1,ann),True)
   for c,m in self.bridges.items():
    annotations[c]=item(0x2006,p(0,0,1,0,M[m],aset),True)
  codes={};classes={};values={}
  for n in C:
   for group in self.classes[n][3][2:]:
    for ref,flags,fn in group:
     if fn:
      codes[ref]=item(0x2001,fn(ids),True)
  for n in C:
   vals=self.classes[n][4]
   if vals:
    v=u(len(vals))
    for a in vals:
     if type(a)==str:
      num=S[a];sz=max(1,(num.bit_length()+7)//8)
      v+=bytes([0x17+(sz-1)*32])+num.to_bytes(sz,'little')
     else:v+=a
    values[n]=item(0x2005,v)
  for n in C:
   groups=self.classes[n][3]
   if not any(groups):continue
   data0=b''.join(u(len(g)) for g in groups)
   for i,g in enumerate(groups):
    table=F if i<2 else M
    prev=0
    for ref,flags,fn in sorted(g,key=lambda r:table[r[0]]):
     data0+=u(table[ref]-prev)+u(flags)
     if i>=2:data0+=u(codes.get(ref,0))
     prev=table[ref]
   classes[n]=item(0x2000,data0)
  pad();mapoff=off();toc.append((0x1000,1,mapoff))
  data+=p(len(toc))+b''.join(p(*t) for t in toc)
  body=p(*strings)+p(*(S[t] for t in T))
  for q in Q:
   r,ts=proto(q);body+=p(S[short(q)],T[r],lists[ts])
  for f in F:
   c,name,t=fparts(f);body+=h(T[c],T[t])+p(S[name])
  for m in M:
   c,name,q=mparts(m);body+=h(T[c],Q[q])+p(S[name])
  for n in C:
   par,flags,ifs,groups,vals=self.classes[n]
   body+=p(T[n],flags,T[par],lists[ifs],0xffffffff,annotations.get(n,0),classes.get(n,0),values.get(n,0))
  assert len(body)+112==start
  raw=p(off(),112,0x12345678,0,0,mapoff,*heads,len(data),start)+body+data
  raw=hashlib.sha1(raw).digest()+raw
  return b'dex\n038\0'+p(zlib.adler32(raw))+raw
class Code:
 def __init__(self,dex,owner,name,flags=1,regs=16):
  self.file=dex;self.words=[];self.labels={};self.patches=[];self.tries=[]
  self.outs=0;self.regs=regs;self.name=name
  ref=owner+'->'+name
  self.ins=sum((2 if x in ('J','D') else 1) for x in short(mparts(ref)[2])[1:])+(0 if flags&8 else 1)
  self.this=regs-self.ins
  dex.member(owner,2 if flags&10 or name.startswith('<') else 3,ref,flags,self.emit)
 def pos(self):return len(self.words)
 def op(self,*words):self.words.extend(words)
 def label(self,s):
  assert s not in self.labels
  self.labels[s]=self.pos()
 def patch(self,k,name):
  if k!='b':self.file.use(k,name)
  self.patches.append((self.pos()+1,k,name))
 def const(self,r,v):
  if -8<=v<8:self.op(0x12+r*256+(v&15)*4096)
  elif -32768<=v<32768:self.op(0x13+r*256,v&65535)
  else:self.op(0x14+r*256,v&65535,(v>>16)&65535)
 def string(self,r,val):self.patch('s',val);self.op(0x1a+r*256,0)
 def typeop(self,op,r,t):self.patch('t',t);self.op(op+r*256,0)
 def cast(self,r,t):self.typeop(0x1f,r,t)
 def new(self,r,t,args='',params=()):
  self.typeop(0x22,r,t);self.call('d',t+'-><init>('+args+')V',[r,*params])
 def call(self,kind,ref,regs=(),dest=None):
  n=len(regs);assert n<=5 and all(0<=r<self.regs for r in regs)
  q=short(mparts(ref)[2]);assert n==(kind!='s')+sum(2 if x in 'JD' else 1 for x in q[1:]),ref
  self.outs=max(self.outs,n)
  self.patch('m',ref)
  self.op(0x6e+'vudsi'.index(kind)+4096*n+(regs[4]*256 if n==5 else 0),0,sum(r<<(4*i) for i,r in enumerate(regs[:4])))
  if dest is not None:
   assert q[0]!='V'
   self.op((0x0c if q[0]=='L' else 0x0b if q[0] in 'JD' else 0x0a)+dest*256)
 def field(self,op,ref,value,obj=0):
  self.patch('f',ref);self.op(op+256*value+4096*obj,0)
 def test(self,cmp,r,label,r2=None):
  self.patch('b',label)
  self.op((0x38 if r2 is None else 0x32)+['eq','ne','lt','ge','gt','le'].index(cmp)+r*256+(r2 or 0)*4096,0)
 def go(self,label):self.patch('b',label);self.op(0x29,0)
 def ret(self,r=None):
  if r is None:self.op(0x0e)
  else:self.op((0x11 if self.name.split(')')[-1][0] in 'L[' else 0x0f)+r*256)
 def protect(self,begin,end,handler):
  self.tries.append((begin,end,handler))
 def catch(self,handler,reg=0):
  self.label(handler);self.op(0x0d+reg*256)
 def emit(self,ids):
  for i,k,x in self.patches:
   if k=='b':
    delta=self.labels[x]-(i-1);assert delta and abs(delta)<32768
    self.words[i]=delta&65535
   else:self.words[i]=ids[k][x]
  out=h(self.regs,self.ins,self.outs,len(self.tries))+p(0,self.pos())+h(*self.words)
  if self.tries:
   out+=bytes(align(len(out)))
   handlers=u(len(self.tries));last=0
   for a,b,handler in self.tries:
    lo,hi=self.labels[a],self.labels[b]; assert last<=lo<hi
    last=hi;out+=p(lo)+h(hi-lo,len(handlers))
    handlers+=u(0)+u(self.labels[handler])
   out+=handlers
  return out
