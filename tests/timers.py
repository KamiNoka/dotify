from pathlib import Path
import subprocess
t=next(Path('submodules').rglob('ChatMessageTextBubbleContentNode.swift'))
old=subprocess.check_output(['git','show','HEAD:'+str(t)],text=True)
new=t.read_text()
timer=Path('submodules/SSignalKit/SwiftSignalKit/Source/Timer.swift').read_text().replace('public func start() {','public func start() { starts += 1')
swift="""import Foundation
var starts = 0
public class Queue {
 let queue = DispatchQueue.main
 static let main = Queue()
 static func mainQueue() -> Queue { main }
}
class Atomic<T> {
 var value:T
 let lock=NSLock()
 init(value:T){ self.value=value }
 func modify(_ transform:(T)->T)->T {
 lock.lock()
 defer { lock.unlock() }
 value=transform(value)
 return value
 }
}
enum Visibility {case visible,none}
typealias SwiftTimer = Timer
enum SwiftSignalKit {typealias Timer=SwiftTimer}
struct ControlledTransition {
 enum Curve {case easeInOut}
 init(duration:Double,curve:Curve,interactive:Bool){}
}
"""+timer+"""
class Cell {
 var visibility = Visibility.visible
 var requestFullUpdate: ((ControlledTransition)->Void)?
 private var relativeDateTimer: (timer: SwiftSignalKit.Timer, period: Int32)?
"""+new[new.index('    private var kagePeriod'):new.index('    override public var visibility:')]+"""
 func layout(before:Bool,period formattedDateUpdatePeriod:Int32?) {
 let strongSelf = self
 if before {
"""+old[old.index('                            if let formattedDateUpdatePeriod {'):old.index('                            if strongSelf.isSummaryApplied')]+"""
 } else {
 kagePeriod=formattedDateUpdatePeriod
 updateRelativeTimer()
 }
 }
}
for _ in 0..<4 {
 for before in [true,false] {
 starts=0
 let cells=(0..<20).map{_ in Cell()}
 let begin=DispatchTime.now().uptimeNanoseconds
 for i in 0..<500 {
 for cell in cells {
 cell.visibility=(i>=200 && i<300) ? .none : .visible
 cell.layout(before:before,period:i<400 ? 60 : 1)
 }
 }
 let end=DispatchTime.now().uptimeNanoseconds
 print(before ? "base":"Kage",starts,Double(end-begin)/1e6)
 precondition(starts==(before ? 10000 : 60))
 }
}
"""
Path('/tmp/bench.swift').write_text(swift)
