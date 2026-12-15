// Local screen processing for scripts/ggen. Never interacts with the device.
import Foundation
import CoreGraphics
import ImageIO
import Vision

enum ScreenError: Error { case badImage, badCrop, saveFailed }

// The page layout can be unchanged while a label, selected unit or price changes.
// Compare the actual target at native resolution, excluding most background motion.
func changed(_ first: CGImage, _ second: CGImage, _ rect: CGRect, limit: Int) throws -> Bool {
    guard let a = first.cropping(to: rect), let b = second.cropping(to: rect),
          a.width == b.width, a.height == b.height else { throw ScreenError.badCrop }
    let old = try render(a, a.width, a.height, gray: true)
    let new = try render(b, b.width, b.height, gray: true)
    guard let op = old.data?.assumingMemoryBound(to: UInt8.self),
          let np = new.data?.assumingMemoryBound(to: UInt8.self) else { throw ScreenError.badImage }
    var n = 0
    for i in 0..<(a.width * a.height) where abs(Int(op[i]) - Int(np[i])) > 62 {
        n += 1
        if n > limit { return true }
    }
    return false
}

func render(_ input: CGImage, _ width: Int, _ height: Int, gray: Bool) throws -> CGContext {
    guard let ctx = CGContext(data: nil, width: width, height: height, bitsPerComponent: 8,
                              bytesPerRow: width * (gray ? 1 : 4),
                              space: gray ? CGColorSpaceCreateDeviceGray() : CGColorSpaceCreateDeviceRGB(),
                              bitmapInfo: gray ? 0 : CGImageAlphaInfo.noneSkipLast.rawValue)
    else { throw ScreenError.badImage }
    ctx.interpolationQuality = .high
    ctx.draw(input, in: CGRect(x: 0, y: 0, width: width, height: height))
    return ctx
}

func save(_ image: CGImage, _ path: String) throws {
    let url = URL(fileURLWithPath: path)
    // Every preview stays in the agent's context; JPEG is about 3x smaller than PNG.
    let jpeg = path.hasSuffix(".jpg")
    guard let dest = CGImageDestinationCreateWithURL(url as CFURL, (jpeg ? "public.jpeg" : "public.png") as CFString, 1, nil)
    else { throw ScreenError.saveFailed }
    CGImageDestinationAddImage(dest, image, jpeg ? [kCGImageDestinationLossyCompressionQuality: 0.85] as CFDictionary : nil)
    if !CGImageDestinationFinalize(dest) { throw ScreenError.saveFailed }
}

// A .raw file is `adb exec-out screencap` without -p: little-endian width, height,
// format and (on newer Android) colour space, then RGBA. The device needs ~0.3 s to make a PNG.
func load(_ path: String) throws -> CGImage {
    let url = URL(fileURLWithPath: path)
    if path.hasSuffix(".raw") {
        let data = try Data(contentsOf: url)
        let field = { (at: Int) in (0..<4).reduce(0) { $0 | Int(data[at + $1]) << (8 * $1) } }
        guard data.count >= 16 else { throw ScreenError.badImage }
        let w = field(0), h = field(4), size = w * h * 4
        guard w > 0, h > 0, [12, 16].contains(data.count - size),
              let provider = CGDataProvider(data: data.subdata(in: (data.count - size)..<data.count) as CFData),
              let space = CGColorSpace(name: CGColorSpace.sRGB),
              let image = CGImage(width: w, height: h, bitsPerComponent: 8, bitsPerPixel: 32, bytesPerRow: w * 4,
                                  space: space, bitmapInfo: CGBitmapInfo(rawValue: CGImageAlphaInfo.noneSkipLast.rawValue),
                                  provider: provider, decode: nil, shouldInterpolate: false, intent: .defaultIntent)
        else { throw ScreenError.badImage }
        return image
    }
    guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else { throw ScreenError.badImage }
    return image
}

func inspect(_ args: [String]) throws {
    guard args.count >= 2 else { throw ScreenError.badImage }
    let image = try load(args[1])
    let w = image.width, h = image.height
    var info: [String: Any] = ["width": w, "height": h]
    switch args[0] {
    case "check":
        guard args.count == 6, let x = Int(args[3]), let y = Int(args[4]) else { throw ScreenError.badImage }
        let current = try load(args[2])
        guard current.width == w, current.height == h else { throw ScreenError.badImage }
        // "target" checks only the button; "strict" also checks the central panel.
        let strict = args[5] == "strict"
        let bounds = CGRect(x: 0, y: 0, width: w, height: h)
        let target = CGRect(x: x-76, y: y-30, width: 152, height: 60).intersection(bounds)
        var different = try changed(image, current, target, limit: args[5] == "normal" ? 150 : 30)
        if !different && strict {
            let panel = bounds.insetBy(dx: bounds.width * 0.24, dy: bounds.height * 0.06).integral
            different = try changed(image, current, panel, limit: 80)
        }
        info["match"] = !different
    case "preview":
        let scale = min(1, 960.0 / Double(w), 540.0 / Double(h))
        let small = try render(image, Int(Double(w) * scale), Int(Double(h) * scale), gray: false)
        guard let result = small.makeImage() else { throw ScreenError.badImage }
        try save(result, args[2])
        if args.count > 3 { try save(image, args[3]) }
    case "crop":
        let parts = args.dropFirst(3).compactMap { Int($0) }
        guard parts.count == 4 else { throw ScreenError.badCrop }
        let rect = CGRect(x: parts[0], y: parts[1], width: parts[2], height: parts[3])
        guard CGRect(x: 0, y: 0, width: w, height: h).contains(rect), !rect.isEmpty,
              let result = image.cropping(to: rect) else { throw ScreenError.badCrop }
        try save(result, args[2])
    case "sample":
        let ctx = try render(image, 96, 54, gray: true)
        guard let bytes = ctx.data else { throw ScreenError.badImage }
        info["pixels"] = Data(bytes: bytes, count: 96 * 54).base64EncodedString()
    case "ocr", "scan":
        let request = VNRecognizeTextRequest()
        let fast = args[0] == "scan"
        request.recognitionLevel = fast ? .fast : .accurate
        request.recognitionLanguages = fast ? ["en-US"] : ["ja-JP", "en-US"]
        request.usesLanguageCorrection = false
        try VNImageRequestHandler(cgImage: image).perform([request])
        var words = (request.results ?? []).compactMap { item -> [String: Any]? in
            guard let text = item.topCandidates(1).first else { return nil }
            return ["text": text.string, "score": text.confidence,
                    "x": Int(item.boundingBox.midX * Double(w)),
                    "y": Int((1 - item.boundingBox.midY) * Double(h))]
        }
        // Vision can miss small Latin button labels in a Japanese full-screen pass.
        if !fast, w == 1920, h == 1080, words.contains(where: { $0["text"] as? String == "受取結果" }),
           !words.contains(where: { $0["text"] as? String == "OK" }),
           let button = image.cropping(to: CGRect(x: 810, y: 943, width: 300, height: 102)) {
            request.recognitionLanguages = ["en-US"]
            try VNImageRequestHandler(cgImage: button).perform([request])
            for item in request.results ?? [] {
                if let label = item.topCandidates(1).first, label.string == "OK" {
                    words.append(["text": "OK", "score": label.confidence,
                                  "x": 810 + Int(item.boundingBox.midX * 300),
                                  "y": 943 + Int((1 - item.boundingBox.midY) * 102)])
                }
            }
        }
        // The slash in "4/37" is sometimes lost on the full LV selection screen.
        let readable = words.contains { word in
            abs((word["x"] as? Int ?? 0) - 960) < 60 && abs((word["y"] as? Int ?? 0) - 400) < 25
            && (word["score"] as? Float ?? 0) >= 0.5
        }
        if !fast, !readable, w == 1920, h == 1080, words.contains(where: { $0["text"] as? String == "LVアップ" }),
           let strip = image.cropping(to: CGRect(x: 875, y: 370, width: 170, height: 60)),
           let enlarged = try render(strip, 340, 120, gray: false).makeImage() {
            request.recognitionLanguages = ["en-US"]
            try VNImageRequestHandler(cgImage: enlarged).perform([request])
            for item in request.results ?? [] {
                guard let label = item.topCandidates(1).first, label.confidence >= 0.5,
                      label.string.range(of: #"^\d+/\d+$"#, options: .regularExpression) != nil else { continue }
                let x = 875 + Int(item.boundingBox.midX * 170)
                words.append(["text": label.string, "score": label.confidence, "x": x, "y": 400])
            }
        }
        info["words"] = words
    default: throw ScreenError.badImage
    }
    FileHandle.standardOutput.write(try JSONSerialization.data(withJSONObject: info))
}

do { try inspect(Array(CommandLine.arguments.dropFirst())) }
catch {
    FileHandle.standardError.write(Data("screen: \(error)\n".utf8))
    exit(1)
}
