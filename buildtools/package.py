"""Pack an offline UI and sign an Android package with APK signature schemes v1 and v2."""
import io,os,zipfile,base64,hashlib,datetime,struct
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization as ser
from cryptography.hazmat.primitives.asymmetric import padding,rsa
from cryptography.hazmat.primitives.serialization import pkcs7
from cryptography.x509.oid import NameOID
from dex import p,h
from android import build
from manifest import resource_table,manifest,widget_info,widget_layout
def b64(b):return base64.b64encode(b).decode()
def sha(b):return hashlib.sha256(b).digest()
def blob(b):return p(len(b))+b
def identity(path):
 if path.is_file():
  data=path.read_bytes()
  return ser.load_pem_private_key(data,None),x509.load_pem_x509_certificate(data)
 key=rsa.generate_private_key(public_exponent=65537,key_size=3072)
 now=datetime.datetime.now(datetime.timezone.utc)
 name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'HMZ 5G')])
 cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
       .serial_number(x509.random_serial_number()).not_valid_before(now-datetime.timedelta(days=30))
       .not_valid_after(now+datetime.timedelta(days=365*30)).sign(key,hashes.SHA256()))
 with open(os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:
  f.write(key.private_bytes(ser.Encoding.PEM,ser.PrivateFormat.PKCS8,ser.NoEncryption())+cert.public_bytes(ser.Encoding.PEM))
 return key,cert
def signed_zip(files,key,cert):
 def section(name,data):
  return ('Name: '+name+'\r\nSHA-256-Digest: '+b64(sha(data))+'\r\n\r\n').encode()
 sections={k:section(k,d) for k,d in files.items()}
 mf=b'Manifest-Version: 1.0\r\nCreated-By: HMZ\r\n\r\n'+b''.join(sections.values())
 sf=b'Signature-Version: 1.0\r\nCreated-By: HMZ\r\nX-Android-APK-Signed: 2\r\nSHA-256-Digest-Manifest: '+b64(sha(mf)).encode()+b'\r\n\r\n'+b''.join(section(k,s) for k,s in sections.items())
 signature=(pkcs7.PKCS7SignatureBuilder().set_data(sf).add_signer(cert,key,hashes.SHA256())
   .sign(ser.Encoding.DER,[pkcs7.PKCS7Options.Binary,pkcs7.PKCS7Options.DetachedSignature,pkcs7.PKCS7Options.NoAttributes]))
 files.update({'META-INF/MANIFEST.MF':mf,'META-INF/HMZ.SF':sf,'META-INF/HMZ.RSA':signature})
 io_file=io.BytesIO()
 with zipfile.ZipFile(io_file,'w') as archive:
  for name,raw in files.items():
   info=zipfile.ZipInfo(name,(2026,1,1,0,0,0));info.external_attr=0o100644<<16
   if name.endswith(('.arsc','.png')):
    info.compress_type=zipfile.ZIP_STORED
    length=(-(io_file.tell()+30+len(name)))%4
    if length:info.extra=h(0xface,length)+bytes(length)
   else:info.compress_type=zipfile.ZIP_DEFLATED
   archive.writestr(info,raw,compresslevel=9)
 return io_file.getvalue()
def sign_v2(raw,key,cert):
 eocd=raw[-22:];assert eocd.startswith(b'PK\x05\x06')
 pos=struct.unpack_from('<I',eocd,16)[0]
 data,cd=raw[:pos],raw[pos:-22]
 digests=[]
 for area in (data,cd,eocd):
  for j in range(0,len(area),1048576):
   part=area[j:j+1048576];digests.append(sha(b'\xa5'+blob(part)))
 digest=sha(b'\x5a'+p(len(digests))+b''.join(digests))
 algorithm=p(0x0103)
 pub=key.public_key().public_bytes(ser.Encoding.DER,ser.PublicFormat.SubjectPublicKeyInfo)
 signed=blob(blob(algorithm+blob(digest)))+blob(blob(cert.public_bytes(ser.Encoding.DER)))+blob(b'')
 sig=key.sign(signed,padding.PKCS1v15(),hashes.SHA256())
 signer=blob(signed)+blob(blob(algorithm+blob(sig)))+blob(pub)
 pair=p(0x7109871a)+blob(blob(signer))
 q=lambda n:struct.pack('<Q',n)
 block=q(len(pair))+pair
 length=q(len(block)+24)
 block=length+block+length+b'APK Sig Block 42'
 return data+block+cd+eocd[:16]+p(pos+len(block))+eocd[20:]
def bundled():
 a=Path('assets')
 css=(a/'style.css').read_text()
 for font in a.glob('*.ttf'):
  css=css.replace('url('+font.name+')','url(data:font/ttf;base64,'+b64(font.read_bytes())+')')
 js=(a/'app.js').read_text()
 html=(a/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
 html=html.replace('<script src="app.js"></script>','<script>'+js+'</script>')
 return html.replace("script-src 'self'","script-src 'sha256-"+b64(sha(js.encode()))+"'")
def apk(dest,keyfile):
 files={'AndroidManifest.xml':manifest(),'resources.arsc':resource_table(),
  'res/layout/widget.xml':widget_layout(),'res/xml/info.xml':widget_info(),
  'res/drawable/hmz.png':Path('vendor/mark.png').read_bytes(),
  'res/drawable/quick.png':Path('vendor/quick.png').read_bytes(),
  'classes.dex':build(),'classes2.dex':Path('vendor/shizuku.dex').read_bytes(),
  'assets/index.html':bundled().encode()}
 for lic in sorted(Path('assets').glob('NOTICE-*.txt')):files[lic.as_posix()]=lic.read_bytes()
 key,cert=identity(keyfile)
 dest.write_bytes(sign_v2(signed_zip(files,key,cert),key,cert))
 print('APK:',dest,len(dest.read_bytes()),'bytes')
 print('SHA256:',sha(dest.read_bytes()).hex())
 print('Signer:',cert.fingerprint(hashes.SHA256()).hex())
