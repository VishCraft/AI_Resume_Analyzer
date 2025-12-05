
import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from analyzers.file_parser import extract_text_from_file
from analyzers.resume_nlp import extract_resume_entities
from analyzers.scoring import compute_ats_score, compute_role_suggestions, compute_job_match
from analyzers.openai_client import generate_ai_insights

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "resume_file" not in request.files:
            flash("No file part in the request.")
            return redirect(request.url)

        file = request.files["resume_file"]
        job_description = request.form.get("job_description") or ""

        if file.filename == "":
            flash("No file selected.")
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(save_path)

            resume_text = extract_text_from_file(save_path)
            if not resume_text.strip():
                flash("Could not extract text from the uploaded resume.")
                return redirect(request.url)

            parsed = extract_resume_entities(resume_text)
            ats_score, ats_feedback = compute_ats_score(resume_text, parsed)
            role_suggestions = compute_role_suggestions(parsed)

            match_score = None
            missing_keywords = []
            if job_description.strip():
                match_score, missing_keywords = compute_job_match(parsed, job_description)

            ai_insights = generate_ai_insights(
                resume_text=resume_text,
                parsed=parsed,
                ats_score=ats_score,
                ats_feedback=ats_feedback,
                role_suggestions=role_suggestions,
                match_score=match_score,
                missing_keywords=missing_keywords,
                job_description=job_description,
            )

            return render_template(
                "result.html",
                resume_filename=filename,
                parsed=parsed,
                ats_score=ats_score,
                ats_feedback=ats_feedback,
                role_suggestions=role_suggestions,
                match_score=match_score,
                missing_keywords=missing_keywords,
                ai_insights=ai_insights,
            )
        else:
            flash("Unsupported file type. Please upload a PDF, DOCX, or TXT file.")
            return redirect(request.url)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
