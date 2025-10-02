import os
from flask import Flask, request, jsonify, send_file
from werkzeug.utils import secure_filename
from resume_optimizer import optimize_resume_any_file
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER


@app.route("/optimize", methods=["POST"])
def optimize():
    print("🚀 Received optimization request")
    if "resume" not in request.files or "jobDescription" not in request.form:
        print("❌ Missing resume or job description")
        return jsonify({"error": "Missing resume or job description"}), 400

    file = request.files["resume"]
    job_description = request.form["jobDescription"]

    print(f"✅ File received: {file.filename}")
    print(f"✅ Job description length: {len(job_description)} characters")

    try:
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(input_path)
        print(f"📂 Saved uploaded resume to: {input_path}")

        base_name, _ = os.path.splitext(filename)
        output_path = os.path.join(app.config["OUTPUT_FOLDER"], f"optimized_{base_name}.docx")

        print("🔧 Running resume optimization...")
        result_path = optimize_resume_any_file(input_path, job_description, output_path)

        print(f"✅ Optimization complete, returning file: {result_path}")
        return send_file(result_path, as_attachment=True)

    except Exception as e:
        print(f"❌ ERROR during optimization: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🟢 Starting Resume Optimizer Server on http://127.0.0.1:5001")
    app.run(port=5001, debug=True)

