import os,subprocess,sys,struct,zipfile,tempfile,plistlib,io,secrets
from pathlib import Path
prog=Path('package.py').resolve()
with tempfile.TemporaryDirectory() as d:
 os.chdir(d)
 root='Payload/Telegram.app/'
 meta=dict(CFBundleDisplayName='Kagegram',CFBundleVersion='248',CFBundleIdentifier='app.kaminoka.jerkgram.privacy',CFBundleExecutable='Telegram')
 icons={f'Kage{i:02}':{'CFBundleIconFiles':[f'Kage{i:02}']} for i in range(1,11)}
 for family in ['CFBundleIcons','CFBundleIcons~ipad']:
  meta[family]={'CFBundlePrimaryIcon':{'CFBundleIconName':'KagePrimary'},'CFBundleAlternateIcons':icons}
 with zipfile.ZipFile('mock.ipa' ,'w',zipfile.ZIP_DEFLATED) as z:
  for name in icons:
   for suffix in ['@2x','@3x','Ipad','Ipad@2x','LargeIpad@2x']:
    z.writestr(root+name+suffix+'.png',b'fixture')
  z.writestr(root+'Info.plist' ,plistlib.dumps(meta))
  z.writestr(root+'Telegram',struct.pack('<II',0xfeedfacf,0x100000c))
  z.writestr(root+'r',bytes(129000))
 run=[sys.executable,str(prog),'mock.ipa']
 subprocess.run(run+['--verify'],check=True)
 assert subprocess.run(run,env={},stderr=subprocess.DEVNULL).returncode!=0
 digest=secrets.token_hex(16)
 subprocess.run(run,env={'TG_APP_ID':'123','TG_APP_HASH':digest},check=True)
 with zipfile.ZipFile('Kagegram-248.zip') as archive,zipfile.ZipFile(io.BytesIO(archive.read('Kagegram-248.ipa'))) as z:
  assert z.read(root+'r')==bytes(129000)
  assert plistlib.loads(z.read(root+'Info.plist'))==dict(meta,JerkgramTelegramAPIId=123,JerkgramTelegramAPIHash=digest)
  assert os.stat('Kagegram-248.zip').st_mode&0o077==0
 print('fixture package, permissions and missing-config checks OK')
