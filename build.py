"""Generate the signed Android release. The signing key must stay outside the source archive."""
from pathlib import Path
import os,sys,argparse
os.chdir(Path(__file__).absolute().parent)
sys.path.insert(0,'buildtools')
from package import apk
parser=argparse.ArgumentParser()
parser.add_argument('--key',type=Path,default=Path('private.pem'))
parser.add_argument('--out',type=Path,default=Path('dist'))
opts=parser.parse_args()
opts.out.mkdir(exist_ok=True,parents=True)
apk(opts.out/'HMZ-5G-4.0.0.apk',opts.key)
