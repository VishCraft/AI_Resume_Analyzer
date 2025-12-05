
import re
from typing import Dict, List

TECH_SKILLS = [
    "python", "java", "c++", "javascript", "typescript", "react", "angular",
    "node.js", "spring", "spring boot", "django", "flask", "fastapi",
    "sql", "mysql", "postgresql", "mongodb", "redis",
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform",
    "pandas", "numpy", "scikit-learn", "pytorch", "tensorflow",
    "nlp", "machine learning", "deep learning", "data analysis",
    "git", "ci/cd", "jenkins", "kafka", "spark",
]

SOFT_SKILLS = [
    "communication", "leadership", "teamwork", "problem solving",
    "stakeholder management", "mentoring", "presentation", "collaboration",
    "analytical", "critical thinking", "ownership",
]

ROLE_KEYWORDS = {
    "backend developer": ["spring", "spring boot", "rest", "microservices", "java", "node.js"],
    "full stack developer": ["react", "angular", "frontend", "backend", "full stack"],
    "data analyst": ["sql", "power bi", "tableau", "excel", "pandas", "data analysis"],
    "data engineer": ["spark", "kafka", "etl", "data pipeline", "airflow"],
    "ml engineer": ["ml", "machine learning", "pytorch", "tensorflow", "model"],
    "devops engineer": ["ci/cd", "docker", "kubernetes", "terraform", "jenkins"],
    "cloud engineer": ["aws", "azure", "gcp", "cloud"],
    "frontend developer": ["react", "angular", "vue", "javascript", "typescript"],
}


def extract_resume_entities(resume_text: str) -> Dict:
    text_lower = resume_text.lower()

    years_pattern = re.compile(r"(\d+)[+ ]+years? of experience", re.IGNORECASE)
    years_match = years_pattern.search(resume_text)
    years_of_experience = None
    if years_match:
        try:
            years_of_experience = int(years_match.group(1))
        except ValueError:
            years_of_experience = None

    found_tech = sorted({skill for skill in TECH_SKILLS if skill in text_lower})
    found_soft = sorted({skill for skill in SOFT_SKILLS if skill in text_lower})

    def extract_section(name_keywords):
        pattern = re.compile(
            r"(?P<header>" + "|".join(name_keywords) + r").*?(?=\n\s*[A-Z][A-Za-z ]{2,}:|\Z)",
            re.IGNORECASE | re.DOTALL,
        )
        match = pattern.search(resume_text)
        if match:
            return match.group(0).strip()
        return ""

    experience_text = extract_section(["experience", "work experience", "professional experience"])
    education_text = extract_section(["education", "academic", "qualifications"])
    projects_text = extract_section(["projects", "personal projects", "academic projects", "experience with"])

    bullets = [line.strip() for line in resume_text.splitlines() if line.strip().startswith(("-", "•"))]

    seniority = "Unknown"
    if years_of_experience is not None:
        if years_of_experience < 2:
            seniority = "Entry-level"
        elif years_of_experience < 5:
            seniority = "Mid-level"
        else:
            seniority = "Senior"

    role_scores = {}
    for role, keywords in ROLE_KEYWORDS.items():
        count = sum(1 for kw in keywords if kw in text_lower)
        if count > 0:
            role_scores[role] = count

    return {
        "years_of_experience": years_of_experience,
        "seniority": seniority,
        "tech_skills": found_tech,
        "soft_skills": found_soft,
        "experience_text": experience_text,
        "education_text": education_text,
        "projects_text": projects_text,
        "bullets": bullets,
        "role_scores": role_scores,
    }
