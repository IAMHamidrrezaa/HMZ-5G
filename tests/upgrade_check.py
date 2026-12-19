"""Confirm the old and new artifacts use the same signer and a higher Android version code."""
import sys,zipfile,hashlib
from pathlib import Path
from check import xml,v2
from cryptography.hazmat.primitives.serialization import pkcs7
from cryptography.hazmat.primitives import hashes
def identity(filename):
 v2signer=v2(Path(filename).read_bytes())
 with zipfile.ZipFile(filename) as z:
  attrs=next(xml(z.read('AndroidManifest.xml')))[1]
  sig=pkcs7.load_der_pkcs7_certificates(z.read('META-INF/HMZ.RSA'))[0]
  assert v2signer==sig.fingerprint(hashes.SHA256()).hex()
  return attrs,v2signer
a,signer=identity(sys.argv[1])
b,other=identity(sys.argv[2])
assert signer==other and a['package']==b['package'] and a['versionCode']<b['versionCode']
print('Matching package and certificate:',b['package'],signer)
print(a['versionName'],a['versionCode'],'->',b['versionName'],b['versionCode'])
