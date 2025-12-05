
import os
from typing import Dict, List, Optional

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client: Optional[OpenAI] = None
if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)


def generate_ai_insights(
    resume_text: str,
    parsed: Dict,
    ats_score: int,
    ats_feedback: List[str],
    role_suggestions: List[Dict],
    match_score: Optional[int],
    missing_keywords: List[str],
    job_description: str,
) -> Dict:
    """
    Call OpenAI (if configured) to generate higher-level insights.
    Returns a dictionary with keys:
      summary_and_recs, tailored_summary
    If no API key is configured, returns simple placeholder text.
    """
    if client is None:
        return {
            "summary_and_recs": (
                "AI insights are disabled because OPENAI_API_KEY is not set.\n"
                "- Configure an OpenAI API key in a .env file to enable rich feedback.\n"
                "- Meanwhile, focus on adding measurable impact, clear tech stack, and role-focused bullets."
            ),
            "tailored_summary": "",
        }

    system_prompt = (
        "You are an expert technical recruiter and resume coach. "
        "Given a software engineer's resume, provide concise, practical feedback."
    )

    user_prompt = (
        "RESUME TEXT:\n"
        f"{resume_text[:6000]}\n\n"
        "PARSED DATA:\n"
        f"- Years of experience: {parsed.get('years_of_experience')}\n"
        f"- Seniority: {parsed.get('seniority')}\n"
        f"- Tech skills: {parsed.get('tech_skills')}\n"
        f"- Soft skills: {parsed.get('soft_skills')}\n"
        f"- Role suggestions: {role_suggestions}\n"
        f"- ATS score: {ats_score}\n"
        f"- ATS feedback: {ats_feedback}\n"
        f"- Job match score: {match_score}\n"
        f"- Missing keywords (from job description): {missing_keywords}\n"
        f"- Job description (if provided): {job_description[:2000]}\n\n"
        "1) In 4–6 bullet points, summarize the candidate's strengths and positioning.\n"
        "2) In 4–6 bullet points, list the most important improvements to make to this resume.\n"
        "3) Suggest a 2–3 sentence professional summary tailored to the candidate's likely target roles.\n"
        "Keep the tone encouraging but direct. Avoid generic advice."
    )

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    full_text = response.output[0].content[0].text
    return {
        "summary_and_recs": full_text,
        "tailored_summary": "",
    }
