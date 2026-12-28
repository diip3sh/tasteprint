import AppKit
import WebKit
// export <svg> <png> <inset> [size]: draws an SVG on a clear square canvas, with room around it, without showing a window
let a=CommandLine.arguments, app=NSApplication.shared; app.setActivationPolicy(.prohibited)
let size=a.count>4 ? Int(a[4])! : 1024
let inset=Double(a[3])!, side=1024-2*inset
let web=WKWebView(frame:NSRect(x:0,y:0,width:1024,height:1024)); web.setValue(false,forKey:"drawsBackground")
let svg=try! String(contentsOfFile:a[1],encoding:.utf8)
class D:NSObject,WKNavigationDelegate{ func webView(_ w:WKWebView,didFinish n:WKNavigation!){ DispatchQueue.main.asyncAfter(deadline:.now()+0.6){ let c=WKSnapshotConfiguration(); c.snapshotWidth=1024
 w.takeSnapshot(with:c){ i,e in guard let i=i else{print(e!);exit(1)}
  let r=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:size,pixelsHigh:size,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!.retagging(with:.sRGB)!
  NSGraphicsContext.current=NSGraphicsContext(bitmapImageRep:r); NSGraphicsContext.current!.imageInterpolation = .high; i.draw(in:NSRect(x:0,y:0,width:size,height:size)); NSGraphicsContext.current!.flushGraphics()
  try! r.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:a[2])); exit(0)}}}}
let d=D(); web.navigationDelegate=d
web.loadHTMLString("<style>*{margin:0}body{background:transparent;overflow:hidden}svg{position:absolute;left:\(inset)px;top:\(inset)px;width:\(side)px;height:\(side)px}</style>"+svg,baseURL:nil)
app.run()
