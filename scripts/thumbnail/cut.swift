import Vision
import CoreImage
import AppKit
for i in 1..<CommandLine.arguments.count {
  let p = CommandLine.arguments[i]; let u = URL(fileURLWithPath: p)
  let h = VNImageRequestHandler(url: u); let r = VNGenerateForegroundInstanceMaskRequest()
  try h.perform([r]); guard let o = r.results?.first else { print("none", p); continue }
  let b = try o.generateMaskedImage(ofInstances: o.allInstances, from: h, croppedToInstancesExtent: false)
  let c = CIImage(cvPixelBuffer: b); let x = CIContext()
  try x.writePNGRepresentation(of: c, to: URL(fileURLWithPath: p.replacingOccurrences(of: ".png", with: "-cut.png")), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
  print("ok", p, o.allInstances.count)
}
