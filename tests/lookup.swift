for _ in 0..<3 {
 let start = DispatchTime.now().uptimeNanoseconds
 for i in 0..<20000 {
   let key=KageText.key(1,.init(peerId:7,namespace:0,id:Int32(i%4000)))
   precondition(KageText.read(key)==nil)
 }
 print(Double(DispatchTime.now().uptimeNanoseconds-start)/1e6)
}
