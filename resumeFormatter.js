// frontend/resumeFormatter.js
import { Document, Packer, Paragraph, TextRun, HeadingLevel } from "docx";
import fs from "fs";
import path from "path";

export async function createResumeDoc(resumeText, style = "modern") {
  // Simple conversion: split into lines, turn headings (ALL CAPS) into headings
  const lines = resumeText.split(/\r?\n/).map(l => l.trim()).filter(Boolean);

  const children = [];
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    // treat a line with all caps (and length < 60) as heading
    if (line === line.toUpperCase() && line.length <= 60) {
      children.push(new Paragraph({
        text: line,
        heading: HeadingLevel.HEADING_2
      }));
    } else {
      children.push(new Paragraph({
        children: [new TextRun({ text: line })],
        spacing: { after: 120 }
      }));
    }
  }

  const doc = new Document({
    sections: [{
      properties: {},
      children
    }]
  });

  const buffer = await Packer.toBuffer(doc);
  const outDir = path.resolve("../shared/output");
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });
  const filename = `tailored_resume_${Date.now()}.docx`;
  const outPath = path.join(outDir, filename);
  fs.writeFileSync(outPath, buffer);
  return outPath;
}
