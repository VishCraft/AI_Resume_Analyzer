
import re
from typing import Dict, List, Tuple


def compute_ats_score(resume_text: str, parsed: Dict) -> Tuple[int, List[str]]:
    feedback: List[str] = []
    score = 100

    if "|" in resume_text or "+" in resume_text.splitlines()[0]:
        score -= 10
        feedback.append("Avoid table-based layouts; they can confuse ATS parsers.")

    headings = ["experience", "education", "skills"]
    for h in headings:
        if h not in resume_text.lower():
            score -= 5
            feedback.append(f"Consider adding or clearly labelling a '{h.title()}' section.")

    bullet_count = sum(1 for line in resume_text.splitlines() if line.strip().startswith(("-", "•")))
    if bullet_count < 5:
        score -= 10
        feedback.append("Use bullet points to describe your responsibilities and achievements.")

    if re.search(r"[★☆◆●■]", resume_text):
        score -= 5
        feedback.append("Avoid decorative symbols; they may not parse well in ATS.")

    words = len(resume_text.split())
    if words < 200:
        score -= 10
        feedback.append("Resume seems very short; consider adding more detail.")
    elif words > 1200:
        score -= 10
        feedback.append("Resume seems very long; consider trimming to 1–2 pages.")

    score = max(0, min(score, 100))

    if score >= 70:
        feedback.insert(0, "Likely to pass many ATS systems, but improvements are still possible.")
    else:
        feedback.insert(0, "May struggle with some ATS systems; consider making the suggested changes.")

    return score, feedback


def compute_role_suggestions(parsed: Dict) -> List[Dict]:
    role_scores = parsed.get("role_scores", {})
    if not role_scores:
        return []

    max_score = max(role_scores.values())
    suggestions = []
    for role, score in sorted(role_scores.items(), key=lambda x: x[1], reverse=True):
        confidence = int((score / max_score) * 100)
        suggestions.append({"role": role.title(), "confidence": confidence})
    return suggestions


def compute_job_match(parsed: Dict, job_description: str) -> Tuple[int, List[str]]:
    jd_lower = job_description.lower()
    resume_skills = set(parsed.get("tech_skills", []) + parsed.get("soft_skills", []))

    matched = {s for s in resume_skills if s in jd_lower}
    missing = [s for s in resume_skills if s not in jd_lower]

    if not resume_skills:
        return 0, []

    match_ratio = len(matched) / len(resume_skills)
    score = int(match_ratio * 100)
    return score, sorted(missing)
