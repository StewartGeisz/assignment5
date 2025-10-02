import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from amplify_client import chat_with_amplify


def text_to_docx(text: str, output_path: str) -> str:
    """Convert plain text to a compact DOCX file."""
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.3)
        section.bottom_margin = Inches(0.3)
        section.left_margin = Inches(0.3)
        section.right_margin = Inches(0.3)

    lines = text.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("* ") or line.startswith("- "):
            p = doc.add_paragraph(line[2:], style="ListBullet")
        else:
            p = doc.add_paragraph(line)
        p.runs[0].font.size = Pt(10)
        p.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

    doc.save(output_path)
    return output_path


def optimize_resume_any_file(resume_path: str, job_description: str, output_path: str):
    """
    Pipeline:
    - Extract text from DOCX
    - Combine with job description
    - Save sent text for debugging
    - Send as plain text to Amplify
    - Save raw response for debugging
    - Post-process into DOCX
    """
    from docx2txt import process as docx2txt_process

    print("📥 Extracting text from DOCX...")
    resume_text = docx2txt_process(resume_path)

    combined_text = f"### JOB DESCRIPTION ###\n{job_description}\n\n### RESUME ###\n{resume_text}"

    # Save sent text
    debug_txt_path = os.path.splitext(output_path)[0] + "_sent.txt"
    with open(debug_txt_path, "w", encoding="utf-8") as f:
        f.write(combined_text)
    print(f"📄 Saved combined input to: {debug_txt_path}")

    # Call Amplify
    print("🔗 Sending request to Amplify...")
    system_prompt = (
        "You are an expert resume optimization AI. "
        "Rewrite the resume concisely and clearly, targeting a hiring manager. "
        "Return only plain text. No Markdown, no tables, no DOCX, no HTML, just raw text."
    )

    response = chat_with_amplify(
        model="gpt-4o-mini",
        temperature=0.3,
        max_tokens=6000,
        message=combined_text,
        system_message=system_prompt,
    )

    debug_response_path = os.path.splitext(output_path)[0] + "_raw_response.txt"
    with open(debug_response_path, "w", encoding="utf-8") as f:
        f.write(str(response))
    print(f"📄 Saved raw Amplify response to: {debug_response_path}")

    if not response or "data" not in response:
        raise RuntimeError("Amplify returned no content")

    optimized_text = response.get("data", "")
    if not optimized_text.strip():
        raise RuntimeError("Amplify returned empty text content")

    final_docx_path = text_to_docx(optimized_text, output_path)
    print(f"✅ Optimized resume saved to DOCX: {final_docx_path}")
    return final_docx_path


if __name__ == "__main__":
    resume_path = "uploads/Resume_2.0.docx"
    job_description = "Software engineer position with focus on backend development."
    output_path = "outputs/optimized_resume.docx"

    optimize_resume_any_file(resume_path, job_description, output_path)


































# import os
# from docx import Document
# from amplify_client import chat_with_amplify


# def parse_docx_to_text(path: str) -> str:
#     """Convert a .docx resume into plain text for prompting."""
#     doc = Document(path)
#     paragraphs = [p.text.strip() for p in doc.paragraphs if p.text and p.text.strip()]
#     return "\n".join(paragraphs)


# def build_system_prompt(style: str = "modern") -> str:
#     """Build the system-level instructions for resume optimization."""
#     return (
#         "You are a professional career coach and resume writer. "
#         "You will be given a candidate's resume and a target job description as raw text. "
#         "Produce a polished, ATS-friendly resume tailored to the job. "
#         "Focus on: strong, quantifiable achievements, job-specific keywords, "
#         "and correct section order (Header, Summary, Skills, Experience, Education, Additional). "
#         f"Resume style: {style}. "
#         "Use a concise, professional tone, and fit the content for one- to two-page length. "
#         "Return only the resume body as plain text with clear section headings "
#         "(e.g., 'SUMMARY', 'SKILLS', 'EXPERIENCE'). "
#         "Do not include commentary, JSON, or markdown — only the resume text."
#     )


# def optimize_resume(resume_docx_path: str, job_description_text: str, style: str = "modern") -> dict:
#     """
#     Optimize a resume given a .docx resume file and a plain-text job description.
#     Returns dict with optimized text and parsed raw inputs.
#     """
#     # Parse resume locally
#     parsed_resume_text = parse_docx_to_text(resume_docx_path)

#     # Build prompt
#     system_message = build_system_prompt(style=style)
#     user_prompt = (
#         "You are a professional resume writer. "
#         "Your goal is to take the provided resume and job description and create a **concise, "
#         "single-page Word resume** that highlights all critical skills, experience, education, and achievements."
#         " Follow these rules:1. **Single-page layout**: Condense content while preserving key information."
#         " Remove filler words, long sentences, or less relevant details."
#         "2. **Sections**: Include clear sections for:- Name and contact info- Summary / Objective- Skills   - Professional Experience   - Education   - Projects / Certifications / Languages (optional if space permits)"
#         "3. **Formatting guidance**:   - Use short bullet points (1-2 lines max)   - Use concise action verbs (“Led,” “Built,” “Developed,” “Achieved”)   - Avoid full paragraphs   - Group similar skills or projects to save space  -small font sizes for body text and slightly larger for headers"
#         "4. **Prioritize relevance**: Tailor content to the provided job description, emphasizing experience and skills that match."
#         "5. **Readable structure**:   - Bold section headers (SUMMARY, SKILLS, EXPERIENCE, EDUCATION)   - Use bullets or short lists   - Maintain proper tiny spacing and indentation"
#         "6. **No unnecessary repetition**: Each achievement or skill should appear once, in the most impactful way."
#         "7. **Output format**: Plain text with clear sections and line breaks suitable for Word document formatting.**Inputs**:- Original resume text: {resume_text}- Job description: {job_description}"
#         "**Goal**: Produce a compact, professional, single-page resume text suitable for saving as a `.docx` file.\n\n"
#         "=== Resume ===\n"
#         f"{parsed_resume_text}\n\n"
#         "=== Job Description ===\n"
#         f"{job_description_text.strip()}"
#     )

#     # Send to Amplify (no file uploads needed)
#     response = chat_with_amplify(
#         assistant_id=None,
#         model="gpt-4o",
#         temperature=0.2,
#         max_tokens=1600,
#         message=user_prompt,
#         system_message=system_message,
#     )

#     return {
#         "optimized_text": response,
#         "parsed_resume": parsed_resume_text,
#         "parsed_job": job_description_text,
#     }
