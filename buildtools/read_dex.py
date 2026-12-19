import struct,sys,re,glob
def uleb(dat,p):
 n=s=0
 while True:
  b=dat[p];p+=1;n|=(b&127)<<s;s+=7
  if b<128:return n,p
class Dex:
 def __init__(self,file):
  dat=open(file,'rb').read();self.dat=dat
  def items(base,fmt):
   n,o=struct.unpack_from('<II',dat,base)
   return list(struct.iter_unpack('<'+fmt,dat[o:o+struct.calcsize('<'+fmt)*n]))
  def getstr(pos):
   _,i=uleb(dat,pos)
   return dat[i:dat.index(0,i)].decode('utf8','replace')
  s=self.s=[getstr(p) for p, in items(56,'I')]
  t=self.t=[s[i] for i, in items(64,'I')]
  def params(p):
   if not p:return ''
   return ''.join(t[i] for i in struct.unpack_from('<%dH'%struct.unpack_from('<I',dat,p)[0],dat,p+4))
  proto=self.proto=['('+params(p)+')'+t[ret] for short,ret,p in items(72,'III')]
  self.fields=[t[c]+'->'+s[n]+':'+t[ty] for c,ty,n in items(80,'HHI')]
  self.methods=[t[c]+'->'+s[n]+proto[p] for c,p,n in items(88,'HHI')]
  self.classes={t[c]:rest for c,*rest in items(96,'IIIIIIII')}
 def defs(self,name):
  p=self.classes[name][-2]
  if not p:return
  counts=[]
  for _ in range(4):v,p=uleb(self.dat,p);counts.append(v)
  for kind,n in enumerate(counts):
   index=0
   for i in range(n):
    di,p=uleb(self.dat,p);index+=di;flags,p=uleb(self.dat,p);off=0
    if kind>1:off,p=uleb(self.dat,p)
    yield kind,flags,(self.fields if kind<2 else self.methods)[index],off
