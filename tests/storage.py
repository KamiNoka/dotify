from pathlib import Path
src=Path('submodules/AccountContext/Sources/AccountContext.swift').read_text()
profile=next(Path('submodules').rglob('KageAppearance.swift')).read_text()
Path('/tmp/store.swift').write_text('''import Foundation
public struct EngineMessage {
 public struct Id { let peerId:Int64; let namespace:Int32; let id:Int32 }
}
extension Int64 { func toInt64() -> Int64 { self } }
'''+src[src.index('public enum KageText'):]+profile[profile.index('public struct KageSkin'):profile.index('public func kageAppearance')]+'''
let key=KageText.key(1,.init(peerId:2,namespace:0,id:3))
let other=[KageText.key(4,.init(peerId:2,namespace:0,id:3)),KageText.key(1,.init(peerId:5,namespace:0,id:3)),KageText.key(1,.init(peerId:2,namespace:0,id:6)),KageText.key(1,.init(peerId:2,namespace:1,id:3))]
let profileKey="kage.profile.1.2"
if CommandLine.arguments.count==1 {
 precondition(KageText.read(key)==nil)
 KageText.write("Тест 🥰",key)
 var skin=KageSkin()
 skin.tint=1
 skin.background=Data([1,2])
 skin.frame=3
 skin.effect=2
 UserDefaults.standard.set(try! PropertyListEncoder().encode(skin),forKey:profileKey)
 skin.frame=2
 UserDefaults.standard.set(try! PropertyListEncoder().encode(skin),forKey:KageSkin.key(1,nil))
} else {
 precondition(KageText.read(key)=="Тест 🥰")
 precondition(other.allSatisfy{KageText.read($0)==nil})
 precondition(KageSkin.read(1,2).background==Data([1,2]) && KageSkin.read(1,2).frame==3)
 precondition(KageSkin.read(2,2).background==nil)
 KageText.write(nil,key)
 UserDefaults.standard.removeObject(forKey:profileKey)
 precondition(KageSkin.read(1,2).frame==2)
 precondition(KageSkin.read(1,2).effect==2)
 UserDefaults.standard.set(try! PropertyListEncoder().encode(KageSkin.read(1,2)),forKey:KageSkin.key(11,nil))
 KageSkin.resetHeaders(1)
 precondition(KageSkin.read(11,2).effect==2)
 KageSkin.resetHeaders(11)
 precondition(KageText.read(key)==nil && KageSkin.read(1,2).background==nil)
 print("restart, isolation and reset OK")
}
UserDefaults.standard.synchronize()
''')
