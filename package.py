"""Run privately outside the checkout. Never give secrets as command arguments."""
import os, re, sys, struct, plistlib, zipfile, tempfile, shutil
from pathlib import Path

def check(z):
    assert z.testzip() is None
    key, = [n for n in z.namelist() if re.fullmatch(r'Payload/[^/]+\.app/Info.plist',n)]
    p = plistlib.loads(z.read(key))
    assert p['CFBundleDisplayName']=='Kage' and str(p['CFBundleVersion'])=='245'
    assert p['CFBundleIdentifier']=='app.kaminoka.jerkgram.privacy'
    with z.open(key[:-10]+p['CFBundleExecutable']) as f:
        assert struct.unpack('<II',f.read(8))==(0xfeedfacf,0x100000c)
    return key,p

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    with zipfile.ZipFile(sys.argv[1]) as src:
        key,p=check(src)
        if sys.argv[2:] == ['--verify']: sys.exit()
        app=os.environ.get('TG_APP_ID','')
        secret=os.environ.get('TG_APP_HASH','')
        assert app.isdecimal() and 0<int(app)<=2147483647 and int(app)!=999999999
        assert re.fullmatch('[a-fA-F0-9]{32}',secret) and int(secret,16)
        p.update(JerkgramTelegramAPIId=int(app),JerkgramTelegramAPIHash=secret)
        os.umask(0o077)
        with tempfile.TemporaryDirectory() as d:
            ipa=Path(d)/'Kage-245.ipa'
            with zipfile.ZipFile(ipa,'w') as dst:
                for i in src.infolist():
                    if i.filename==key: dst.writestr(i,plistlib.dumps(p,fmt=plistlib.FMT_BINARY))
                    else:
                        import copy
                        with src.open(i) as a,dst.open(copy.copy(i),'w') as b: shutil.copyfileobj(a,b)
            with zipfile.ZipFile(ipa) as z: assert check(z)[1]==p
            with zipfile.ZipFile('Kage-245.zip','x') as out: out.write(ipa,ipa.name)
            with zipfile.ZipFile('Kage-245.zip') as out: assert out.testzip() is None
