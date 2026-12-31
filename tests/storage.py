from pathlib import Path
src=Path('submodules/AccountContext/Sources/AccountContext.swift').read_text()
profile=next(Path('submodules').rglob('KageProfile.swift')).read_text()
Path('/tmp/store.swift').write_text('''import Foundation
public struct EngineMessage {
 public struct Id { let peerId:Int64; let namespace:Int32; let id:Int32 }
}
extension Int64 { func toInt64() -> Int64 { self } }
'''+src[src.index('public enum KageText'):]+profile[profile.index('struct KageProfile'):profile.index('final class KageEditor')]+'''
let key=KageText.key(1,.init(peerId:2,namespace:0,id:3))
let other=[KageText.key(4,.init(peerId:2,namespace:0,id:3)),KageText.key(1,.init(peerId:5,namespace:0,id:3)),KageText.key(1,.init(peerId:2,namespace:0,id:6)),KageText.key(1,.init(peerId:2,namespace:1,id:3))]
let profileKey="kage.profile.1.2"
if CommandLine.arguments.count==1 {
 precondition(KageText.read(key)==nil)
 KageText.write("Тест 🥰",key)
 UserDefaults.standard.set(try! PropertyListEncoder().encode(KageProfile(first:"A",last:"B",bio:"C",tint:1,style:2,avatar:Data([1,2]))),forKey:profileKey)
} else {
 precondition(KageText.read(key)=="Тест 🥰")
 precondition(other.allSatisfy{KageText.read($0)==nil})
 precondition(KageProfile.read(profileKey).avatar==Data([1,2]))
 precondition(KageProfile.read("kage.profile.2.2").first.isEmpty)
 KageText.write(nil,key)
 UserDefaults.standard.removeObject(forKey:profileKey)
 precondition(KageText.read(key)==nil && KageProfile.read(profileKey).avatar==nil)
 print("restart, isolation and reset OK")
}
UserDefaults.standard.synchronize()
''')
