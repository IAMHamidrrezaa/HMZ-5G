"""One-time vendor step. Relocate the Shizuku library in the supplied debug APK."""
from read_dex import Dex,uleb
from dex import *
import sys
def size(w,i):
 op=w[i]&255
 if w[i]==0x100:return 4+w[i+1]*2
 if w[i]==0x200:return 2+w[i+1]*4
 if w[i]==0x300:return 4+(w[i+1]*(w[i+2]+(w[i+3]<<16))+1)//2
 if op in [0x18]:return 5
 if op in [3,6,9,0x14,0x17,0x1b,0x24,0x25,0x26,0x2a,0x2b,0x2c] or 0x6e<=op<=0x78:return 3
 if op in [2,5,8,0x13,0x15,0x16,0x19,0x1a,0x1c,0x1f,0x20,0x22,0x23,0x29] or 0x2d<=op<=0x3d or 0x44<=op<=0x6d or 0x90<=op<=0xaf or 0xd0<=op<=0xe2:return 2
 assert op<0xe3,op
 return 1
def linkop(op):
 if op==0x1a:return 's'
 if op in (0x1c,0x1f,0x20,0x22,0x23,0x24,0x25):return 't'
 if 0x52<=op<=0x6d:return 'f'
 if 0x6e<=op<=0x78:return 'm'
 assert op!=0x1b
def relocate(d,out,off):
 src=d.dat
 regs,ins,outs,tr,debug,n=unpack_from('<4HII',src,off)
 w=list(unpack_from('<%dH'%n,src,off+16))
 loc=off+16+2*n;patch=[]
 i=0
 while i<n:
  k=linkop(w[i]&255)
  if k:
   x={'s':d.s,'t':d.t,'f':d.fields,'m':d.methods}[k][w[i+1]]
   out.use(k,x);patch.append((i+1,k,x))
  i+=size(w,i)
 assert i==n
 tries=[]
 if tr:
  loc+=align(loc)
  for i in range(tr):
   start,count,ptr=unpack_from('<IHH',src,loc+i*8)
   pos=loc+tr*8+ptr
   count2=src[pos];pos+=1
   assert count2<128
   if count2&64:count2-=128
   entries=[]
   for j in range(abs(count2)):
    ty,pos=uleb(src,pos);a,pos=uleb(src,pos)
    out.use('t',d.t[ty]);entries.append((d.t[ty],a))
   if count2<=0:
    a,pos=uleb(src,pos);entries.append((None,a))
   tries.append((start,count,count2,entries))
 def emit(ids):
  for i,k,x in patch:w[i]=ids[k][x]
  data=h(regs,ins,outs,tr)+p(0,n)+h(*w)
  if tr:
   handlers=u(tr)
   data+=bytes(align(len(data)))
   for a,b,c,entries in tries:
    data+=p(a)+h(b,len(handlers));handlers+=bytes([c&127])
    for ty,j in entries:
     if ty:handlers+=u(ids['t'][ty])
     handlers+=u(j)
   data+=handlers
  return data
 return emit
def extract(src,dest):
 d=Dex(src);out=File()
 for n,(flags,parent,iface,_,_,_,st) in d.classes.items():
  if not n.startswith(('Lrikka/','Lmoe/shizuku/')):continue
  ifs=[d.t[j] for j in unpack_from('<%dH'%unpack_from('<I',d.dat,iface)[0],d.dat,iface+4)] if iface else []
  out.define(n,d.t[parent],flags,ifs)
  for k,fl,ref,pos in d.defs(n):out.member(n,k,ref,fl,relocate(d,out,pos) if pos else None)
  if st:
   num,ptr=uleb(d.dat,st)
   for i in range(num):
    ch=d.dat[ptr];ty=ch&31
    assert ty in [0x17,0x1e,0x1f,4]
    end=ptr+1+((ch>>5)+1 if ty<0x1e else 0)
    val=d.dat[ptr:end]
    if ty==0x17:
     val=d.s[int.from_bytes(val[1:],'little')];out.use('s',val)
    out.classes[n][4].append(val);ptr=end
 print('Other references:',[t for t in out.syms['t'] if t.lstrip('[').startswith('L') and not t.lstrip('[').startswith(('Landroid/','Ljava/','Lrikka/','Lmoe/'))])
 open(dest,'wb').write(out.build())
if __name__=='__main__':extract(*sys.argv[1:])
