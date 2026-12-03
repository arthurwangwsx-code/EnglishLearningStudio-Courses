import AppKit
import CryptoKit
import Foundation
import ImageIO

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
        guard let diagramType = diagram["type"] as? String,
              ["table", "map", "composition", "bars"].contains(diagramType) else { fatalError("Unsupported diagram type") }
        let isMap = diagramType == "map"
        let isComposition = diagram["type"] as? String == "composition"
        let isBars = diagramType == "bars"
        let cellWidth = 836.0 / Double(columns.count)
        func measuredHeight(_ text: String, size: CGFloat, bold: Bool = false) -> CGFloat {
            let paragraph = NSMutableParagraphStyle(); paragraph.lineBreakMode = .byWordWrapping
            let attributes: [NSAttributedString.Key:Any] = [
                .font:NSFont.systemFont(ofSize:size,weight:bold ? .semibold : .regular),
                .paragraphStyle:paragraph]
            return ceil((text as NSString).boundingRect(
                with:CGSize(width:cellWidth-26,height:CGFloat.greatestFiniteMagnitude),
                options:[.usesLineFragmentOrigin],attributes:attributes).height)
        }
        var rowHeight = 160
        if diagramType == "table" {
            let bodyHeight = cells.flatMap({ $0 }).map({ measuredHeight($0,size:36) }).max() ?? 0
            let headerHeight = columns.map({ measuredHeight($0,size:32,bold:true) }).max() ?? 0
            rowHeight = max(160,Int(max(bodyHeight,headerHeight)+36))
            guard rowHeight <= 600 else { fatalError("Table needs shorter content or fewer columns") }
        }
        let width = 900, height = (isMap || isComposition || isBars) ? 900 : 165 + (cells.count + 1) * rowHeight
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
        } else if isBars {
            guard columns.count == 2, (2...5).contains(cells.count),
                  let maximum = diagram["yMaximum"] as? Double, maximum.isFinite, maximum > 0,
                  let step = diagram["yStep"] as? Double, step.isFinite, step > 0,
                  (2...10).contains(maximum / step), abs((maximum / step).rounded() - maximum / step) < 0.000001,
                  let unit = diagram["unit"] as? String, !unit.isEmpty else { fatalError("Invalid chart axis") }
            let left = 130.0, bottom = 750.0, plotHeight = 500.0, plotWidth = 700.0
            label(unit, CGRect(x:left,y:140,width:700,height:42),size:28,bold:true)
            for tick in 0...Int((maximum / step).rounded()) {
                let value = Double(tick) * step, y = bottom - value / maximum * plotHeight
                let line = NSBezierPath(); line.lineWidth = tick == 0 ? 3 : 1
                NSColor(calibratedWhite:tick == 0 ? 0.25 : 0.76,alpha:1).setStroke()
                line.move(to:CGPoint(x:left,y:y));line.line(to:CGPoint(x:left+plotWidth,y:y));line.stroke()
                label(String(format:"%g",value),CGRect(x:32,y:y-21,width:85,height:44),size:28)
            }
            let slot = plotWidth / Double(cells.count), barWidth = min(100.0,slot*0.58)
            for (index,row) in cells.enumerated() {
                guard let value = Double(row[1]), value.isFinite, value >= 0, value <= maximum,
                      !row[0].isEmpty, row[0].count <= 16 else { fatalError("Invalid chart value or category") }
                let centre = left + (Double(index)+0.5)*slot, barHeight = value / maximum * plotHeight
                rectangle(CGRect(x:centre-barWidth/2,y:bottom-barHeight,width:barWidth,height:barHeight),
                          NSColor(calibratedRed:0.07,green:0.45,blue:0.42,alpha:1))
                label(row[1],CGRect(x:centre-55,y:bottom-barHeight-47,width:110,height:42),size:30,bold:true)
                label(row[0],CGRect(x:centre-slot/2+8,y:bottom+12,width:slot-16,height:82),size:28,bold:true)
            }
            label("Fictional counts / zero baseline / one consistent unit",CGRect(x:32,y:850,width:836,height:42),size:26)
        } else {
        for (index, name) in columns.enumerated() {
            rectangle(CGRect(x: 32+Double(index)*cellWidth, y: 135, width: cellWidth-2, height: Double(rowHeight-8)), NSColor(calibratedRed: 0.07, green: 0.39, blue: 0.36, alpha: 1))
            label(name, CGRect(x: 44+Double(index)*cellWidth, y: 151, width: cellWidth-26, height: Double(rowHeight-28)), size: 32, bold: true, white: true)
        }
        for (rowIndex, values) in cells.enumerated() {
            for (index, value) in values.enumerated() {
                let y = 135 + (rowIndex+1)*rowHeight
                rectangle(CGRect(x: 32+Double(index)*cellWidth, y: Double(y), width: cellWidth-2, height: Double(rowHeight-8)), rowIndex%2 == 0 ? .white : NSColor(calibratedRed: 0.87, green: 0.94, blue: 0.92, alpha: 1))
                label(value, CGRect(x: 44+Double(index)*cellWidth, y: Double(y+11), width: cellWidth-26, height: Double(rowHeight-24)))
            }
        }
        }
        NSGraphicsContext.restoreGraphicsState()
        guard let data = bitmap.representation(using: .png, properties: [:]) else { fatalError("PNG encoding failed") }
        let relative = "assets/diagrams/\(id).png", brief = "docs/media/\(id)-prompt.txt"
        let assetURL = root.appendingPathComponent(relative)
        try data.write(to:assetURL,options:.atomic)
        let readback = try Data(contentsOf:assetURL)
        guard readback == data,
              let decodedSource = CGImageSourceCreateWithData(readback as CFData,nil),
              let decoded = CGImageSourceCreateImageAtIndex(decodedSource,0,
                  [kCGImageSourceShouldCacheImmediately:true] as CFDictionary),
              decoded.width == width, decoded.height == height else { fatalError("Written diagram failed native image decode") }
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
print("Rendered and natively decoded \(count) individually specified teaching diagrams; no learner media used.")
