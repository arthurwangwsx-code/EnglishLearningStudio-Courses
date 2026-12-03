import AppKit
import CryptoKit
import Foundation

// Original code-drawn teaching tables. Data comes from each authored lesson;
// these are instructional diagrams, not photographs or edits of user images.
let root = URL(fileURLWithPath: FileManager.default.currentDirectoryPath, isDirectory: true)
let files = try FileManager.default.contentsOfDirectory(at: root.appendingPathComponent("authoring"), includingPropertiesForKeys: nil).filter { $0.pathExtension == "json" }
let output = root.appendingPathComponent("assets/diagrams", isDirectory: true)
let briefs = root.appendingPathComponent("docs/media", isDirectory: true)
try FileManager.default.createDirectory(at: output, withIntermediateDirectories: true)
try FileManager.default.createDirectory(at: briefs, withIntermediateDirectories: true)
var licenses: [String:String] = [:]
var count = 0
for file in files.sorted(by: { $0.lastPathComponent < $1.lastPathComponent }) {
    guard let rows = try JSONSerialization.jsonObject(with: Data(contentsOf: file)) as? [[String:Any]] else { fatalError("Authored records required") }
    for lesson in rows where lesson["presentation"] as? String == "illustrated" {
        guard let id = lesson["id"] as? String, id.range(of: "^[a-z][a-z0-9-]{0,95}$", options: .regularExpression) != nil,
              let diagram = lesson["diagram"] as? [String:Any], let title = diagram["title"] as? String,
              let columns = diagram["columns"] as? [String], let cells = diagram["rows"] as? [[String]],
              (2...4).contains(columns.count), (1...6).contains(cells.count), cells.allSatisfy({ $0.count == columns.count }) else { fatalError("Invalid diagram data") }
        let isMap = diagram["type"] as? String == "map"
        let isComposition = diagram["type"] as? String == "composition"
        let width = 900, height = (isMap || isComposition) ? 900 : 165 + (cells.count + 1) * 160
        guard let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: width, pixelsHigh: height, bitsPerSample: 8,
            samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0),
              let context = NSGraphicsContext(bitmapImageRep: bitmap) else { fatalError("Bitmap context unavailable") }
        NSGraphicsContext.saveGraphicsState()
        context.cgContext.translateBy(x: 0, y: CGFloat(height)); context.cgContext.scaleBy(x: 1, y: -1)
        NSGraphicsContext.current = NSGraphicsContext(cgContext: context.cgContext, flipped: true)
        func rectangle(_ rect: CGRect, _ color: NSColor) { color.setFill(); NSBezierPath(rect: rect).fill() }
        func label(_ value: String, _ rect: CGRect, size: CGFloat = 36, bold: Bool = false, white: Bool = false) {
            let paragraph = NSMutableParagraphStyle(); paragraph.lineBreakMode = .byWordWrapping
            var attributes: [NSAttributedString.Key:Any] = [.font:NSFont.systemFont(ofSize: size, weight: bold ? .semibold : .regular),
                .foregroundColor:white ? NSColor.white : NSColor(calibratedRed: 0.08, green: 0.17, blue: 0.18, alpha: 1), .paragraphStyle:paragraph]
            var fitted = size
            while fitted > 28 && (value as NSString).boundingRect(with: rect.size, options: [.usesLineFragmentOrigin], attributes: attributes).height > rect.height {
                fitted -= 1
                attributes[.font] = NSFont.systemFont(ofSize: fitted, weight: bold ? .semibold : .regular)
            }
            (value as NSString).draw(in: rect, withAttributes: attributes)
        }
        rectangle(CGRect(x: 0, y: 0, width: width, height: height), NSColor(calibratedRed: 0.95, green: 0.98, blue: 0.97, alpha: 1))
        label(title, CGRect(x: 32, y: 24, width: 836, height: 58), size: 32, bold: true)
        label("Practice information / original fictional scenario", CGRect(x: 32, y: 88, width: 836, height: 30), size: 18)
        if isMap {
            guard let places = diagram["locations"] as? [[String:Any]], (2...6).contains(places.count),
                  let paths = diagram["paths"] as? [[String:String]], (1...6).contains(paths.count) else { fatalError("Map locations and routes required") }
            var points: [String:CGPoint] = [:]
            for place in places {
                guard let key = place["id"] as? String, points[key] == nil,
                      let x = place["x"] as? Double, let y = place["y"] as? Double,
                      x.isFinite, y.isFinite, (0.1...0.85).contains(x), (0.1...0.85).contains(y) else { fatalError("Invalid map location") }
                points[key] = CGPoint(x: 32+x*836, y: 190+y*600)
            }
            label("N ↑", CGRect(x: 770, y: 145, width: 110, height: 55), size: 32, bold: true)
            for path in paths {
                guard let start = path["from"].flatMap({ points[$0] }), let end = path["to"].flatMap({ points[$0] }),
                      let caption = path["label"], start != end else { fatalError("Invalid map route") }
                NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1).setStroke()
                let line = NSBezierPath(); line.lineWidth = 9; line.move(to: start); line.line(to: end); line.stroke()
                let dx=end.x-start.x, dy=end.y-start.y, length=hypot(dx,dy)
                let ux=dx/length, uy=dy/length
                let tip=CGPoint(x:start.x+dx*0.70,y:start.y+dy*0.70)
                let arrow=NSBezierPath(); arrow.move(to:tip)
                arrow.line(to:CGPoint(x:tip.x-ux*29-uy*15,y:tip.y-uy*29+ux*15))
                arrow.line(to:CGPoint(x:tip.x-ux*29+uy*15,y:tip.y-uy*29-ux*15)); arrow.close()
                NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1).setFill(); arrow.fill()
                let middle=CGPoint(x:(start.x+end.x)/2,y:(start.y+end.y)/2)
                let captionRect=abs(dx)>abs(dy) ? CGRect(x:middle.x-125,y:middle.y-72,width:270,height:60) : CGRect(x:middle.x+28,y:middle.y-25,width:300,height:70)
                label(caption, captionRect, size: 30, bold: true)
            }
            for place in places {
                guard let key=place["id"] as? String, let point=points[key], let name=place["name"] as? String else { fatalError("Map place label required") }
                NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1).setFill()
                NSBezierPath(ovalIn:CGRect(x:point.x-17,y:point.y-17,width:34,height:34)).fill()
                let box=CGRect(x:point.x-90,y:point.y+28,width:240,height:70)
                rectangle(box,.white); label(name,box,size:36,bold:true)
            }
            label("Schematic route / not a real navigation map", CGRect(x:32,y:820,width:836,height:45),size:26)
        } else if isComposition {
            guard let shapes = diagram["shapes"] as? [[String:Any]], (2...8).contains(shapes.count) else { fatalError("Composition shapes required") }
            rectangle(CGRect(x:32,y:170,width:836,height:600),NSColor(calibratedRed:0.99,green:0.98,blue:0.94,alpha:1))
            for shape in shapes {
                guard let kind=shape["kind"] as? String, ["rect","ellipse"].contains(kind),
                      let x=shape["x"] as? Double, let y=shape["y"] as? Double,
                      let w=shape["width"] as? Double, let h=shape["height"] as? Double,
                      [x,y,w,h].allSatisfy({ $0.isFinite }), x>=0, y>=0, w>0, h>0, x+w<=1, y+h<=1,
                      let colour=shape["color"] as? String,
                      colour.range(of:"^#[0-9A-Fa-f]{6}$",options:.regularExpression) != nil,
                      let hex=UInt32(colour.dropFirst(),radix:16) else { fatalError("Invalid composition shape") }
                NSColor(calibratedRed:CGFloat((hex>>16)&255)/255,green:CGFloat((hex>>8)&255)/255,blue:CGFloat(hex&255)/255,alpha:1).setFill()
                let rect=CGRect(x:32+x*836,y:170+y*600,width:w*836,height:h*600)
                (kind=="ellipse" ? NSBezierPath(ovalIn:rect) : NSBezierPath(rect:rect)).fill()
            }
            label("Original composition / interpretations may differ",CGRect(x:32,y:820,width:836,height:45),size:26)
        } else {
        let cellWidth = 836.0 / Double(columns.count)
        for (index, name) in columns.enumerated() {
            rectangle(CGRect(x: 32+Double(index)*cellWidth, y: 135, width: cellWidth-2, height: 152), NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1))
            label(name, CGRect(x: 44+Double(index)*cellWidth, y: 151, width: cellWidth-26, height: 132), size: 32, bold: true, white: true)
        }
        for (rowIndex, values) in cells.enumerated() {
            for (index, value) in values.enumerated() {
                let y = 295 + rowIndex*160
                rectangle(CGRect(x: 32+Double(index)*cellWidth, y: Double(y), width: cellWidth-2, height: 152), rowIndex%2 == 0 ? .white : NSColor(calibratedRed: 0.87, green: 0.94, blue: 0.92, alpha: 1))
                label(value, CGRect(x: 44+Double(index)*cellWidth, y: Double(y+11), width: cellWidth-26, height: 136))
            }
        }
        }
        NSGraphicsContext.restoreGraphicsState()
        guard let data = bitmap.representation(using: .png, properties: [:]) else { fatalError("PNG encoding failed") }
        let relative = "assets/diagrams/\(id).png", brief = "docs/media/\(id)-prompt.txt"
        try data.write(to: root.appendingPathComponent(relative), options: .atomic)
        let record: [String:Any] = ["format":1,"asset":relative,"byteCount":data.count,
            "sha256":SHA256.hash(data: data).map { String(format:"%02x",$0) }.joined(),"width":width,"height":height,
            "origin":"Original code-drawn educational diagram from individually authored fictional lesson data; no third-party or user image input",
            "distributionScope":"Owner-authorized original course distribution in the official repository and personal App preview; no general redistribution license asserted",
            "editorialStatus":"draft; owner authorized personal preview before human teaching review","prompt":brief,
            "sourceData":file.lastPathComponent,"generator":"scripts/render_course_diagrams.swift"]
        try JSONSerialization.data(withJSONObject: record, options: [.sortedKeys,.prettyPrinted]).write(to: root.appendingPathComponent(relative).deletingPathExtension().appendingPathExtension("provenance.json"))
        try ("Original teaching diagram brief\n" + String(data: JSONSerialization.data(withJSONObject: diagram, options: [.sortedKeys,.prettyPrinted]), encoding:.utf8)!).write(to: root.appendingPathComponent(brief), atomically:true, encoding:.utf8)
        licenses[relative] = "Owner-authorized original educational diagram for official course distribution and personal App use; teaching review pending"
        count += 1
    }
}
try FileManager.default.createDirectory(at: root.appendingPathComponent("publisher"), withIntermediateDirectories: true)
try JSONSerialization.data(withJSONObject: licenses, options: [.sortedKeys,.prettyPrinted]).write(to: root.appendingPathComponent("publisher/authored-media-licenses.json"))
print("Rendered \(count) individually specified teaching diagrams; no learner media used.")
