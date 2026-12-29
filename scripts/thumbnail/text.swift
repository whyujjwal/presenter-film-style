import AppKit
import CoreText
// text OUT  then groups: STRING SIZE HEXFILL ; all on one line
var a = Array(CommandLine.arguments.dropFirst()); let out = a.removeFirst()
func font(_ f: String, _ s: CGFloat) -> CTFont {
  let d = (CTFontManagerCreateFontDescriptorsFromURL(URL(fileURLWithPath: f) as CFURL) as! [CTFontDescriptor])[0]
  let v = CTFontDescriptorCreateCopyWithAttributes(d, [kCTFontVariationAttribute: [0x77676874: 800]] as CFDictionary)
  return CTFontCreateWithFontDescriptor(v, s, nil)
}
let line = NSMutableAttributedString()
while a.count >= 3 {
  let s = a.removeFirst(), z = CGFloat(Double(a.removeFirst())!), h = Int(a.removeFirst(), radix: 16)!
  let c = CGColor(srgbRed: CGFloat(h >> 16) / 255, green: CGFloat(h >> 8 & 255) / 255, blue: CGFloat(h & 255) / 255, alpha: 1)
  for ch in s { let hi = ch.unicodeScalars.first!.value >= 0x900 && ch.unicodeScalars.first!.value < 0x980
    line.append(NSAttributedString(string: String(ch), attributes: [.init(kCTFontAttributeName as String): font(hi ? "f/hi.woff2" : "f/la.woff2", z), .init(kCTForegroundColorAttributeName as String): c])) }
}
let l = CTLineCreateWithAttributedString(line); let b = CTLineGetBoundsWithOptions(l, .useGlyphPathBounds); let p: CGFloat = 40
let W = Int(b.width + 2 * p), H = Int(b.height + 2 * p)
let x = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
for pass in 0..<2 { for r in CTLineGetGlyphRuns(l) as! [CTRun] {
  let at = CTRunGetAttributes(r) as NSDictionary; let f = at[kCTFontAttributeName] as! CTFont; let c = at[kCTForegroundColorAttributeName] as! CGColor
  let n = CTRunGetGlyphCount(r); var g = [CGGlyph](repeating: 0, count: n), q = [CGPoint](repeating: .zero, count: n)
  CTRunGetGlyphs(r, CFRange(), &g); CTRunGetPositions(r, CFRange(), &q)
  for i in 0..<n { var t = CGAffineTransform(translationX: q[i].x - b.minX + p, y: q[i].y - b.minY + p)
    guard let path = CTFontCreatePathForGlyph(f, g[i], &t) else { continue }
    x.addPath(path); if pass == 0 { x.setStrokeColor(.black); x.setFillColor(.black); x.setLineWidth(26); x.setLineJoin(.round); x.drawPath(using: .fillStroke) } else { x.setFillColor(c); x.fillPath() } } } }
let d = CGImageDestinationCreateWithURL(URL(fileURLWithPath: out) as CFURL, "public.png" as CFString, 1, nil)!
CGImageDestinationAddImage(d, x.makeImage()!, nil); CGImageDestinationFinalize(d); print(out, W, H, CTFontCopyFullName(font("f/hi.woff2", 10)), CTFontCopyFullName(font("f/la.woff2", 10)))
