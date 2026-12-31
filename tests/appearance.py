from pathlib import Path
import hashlib,struct,re
base=Path(__file__).resolve().parents[1]
icons=base/'icons'
assert (base/'Kage.png').read_bytes()==(icons/'G3.png').read_bytes()
seen=set()
for n in range(1,11):
 key=f'Kage{n:02}'
 raw=(icons/(key+'.png')).read_bytes()
 if n<=2: assert raw==(icons/f'G{n}.png').read_bytes()
 seen.add(hashlib.sha256(raw).digest())
 for suffix,width in {'@2x':120,'@3x':180,'Ipad':76,'Ipad@2x':152,'LargeIpad@2x':167,'NotificationIcon':20,'NotificationIcon@2x':40,'NotificationIcon@3x':60}.items():
  png=(icons/(key+'.alticon')/(key+suffix+'.png')).read_bytes()
  assert struct.unpack('>II',png[16:24])==(width,width)
assert len(seen)==10
patch=(base/'kage.patch').read_text()
for name,expected in [('ChatControllerOpenMessageContextMenu.swift','f039eeee68370c7d08e6693b8848ea019fc0832775c2c6a08686d81c9a05f3de'),('ChatMessageTextBubbleContentNode.swift','8dd4e9f717c73c4bb024e2c4bac4202621f5d0a7f5fd65cc50f2d4466f322203'),('AccountContext.swift','9928178e19d5616b0bd7565308a6740a7681dd6b486e2e4eb3999ac01dd05b6f')]:
 section=next(s for s in patch.split('diff --git ') if s.splitlines() and s.splitlines()[0].endswith('/'+name))
 assert hashlib.sha256(section.encode()).hexdigest()==expected
print('G3, G1/G2, 80 resources and unchanged 247 editor, storage, bubbles OK')
