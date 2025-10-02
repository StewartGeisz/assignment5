// // frontend/server.js
// import express from "express";
// import multer from "multer";
// import fetch from "node-fetch";
// import path from "path";
// import fs from "fs";
// import { createResumeDoc } from "./resumeFormatter.js";


import express from "express";
import path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = 3000;

app.use(express.static(path.join(__dirname, "public")));

app.listen(PORT, () => {
  console.log(`Frontend server running on http://localhost:${PORT}`);
});



// app.use(express.static(path.join(__dirname, "public")));







// const app = express();
// const upload = multer({ dest: "uploads/" });

// app.use(express.json());

// app.post("/upload-and-optimize", upload.fields([{ name: "resume" }, { name: "jobdesc" }]), async (req, res) => {
//   try {
//     const resumeFile = req.files["resume"] && req.files["resume"][0];
//     const jobFile = req.files["jobdesc"] && req.files["jobdesc"][0];
//     const style = req.body.style || "modern";

//     if (!resumeFile || !jobFile) {
//       return res.status(400).json({ error: "Both resume and jobdesc files are required (docx)." });
//     }

//     // Build absolute paths
//     const resumePath = path.resolve(resumeFile.path);
//     const jobPath = path.resolve(jobFile.path);

//     // Call Python backend
//     const backendResp = await fetch("http://localhost:5001/optimize", {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ resumePath, jobPath, style })
//     });

//     const backendJson = await backendResp.json();
//     if (!backendJson.success) {
//       return res.status(500).json({ error: backendJson.error || "Backend error" });
//     }

//     const optimizedText = backendJson.optimized_text;

//     // Create a docx file from optimized text
//     const outputPath = await createResumeDoc(optimizedText, style);

//     // Send file for download
//     res.download(outputPath, (err) => {
//       // cleanup uploaded files after response
//       try { fs.unlinkSync(resumePath); } catch(e){}
//       try { fs.unlinkSync(jobPath); } catch(e){}
//       // keep output for demo in shared/output/
//     });
//   } catch (err) {
//     console.error(err);
//     res.status(500).json({ error: String(err) });
//   }
// });

// app.listen(3000, () => console.log("Frontend server running on http://localhost:3000"));
