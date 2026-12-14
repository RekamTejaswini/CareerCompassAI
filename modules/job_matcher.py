
import PyPDF2
import re


# Skills database
SKILLS = [
    "python", "java", "c++", "c", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "html", "css",
    "javascript", "react", "flask", "django",
    "streamlit", "pandas", "numpy",
    "tensorflow", "pytorch", "data analysis",
    "communication", "git", "github", "excel",
    "problem solving", "data structures",
    "computer networks", "operating systems"
]


# Extract text from uploaded PDF
def extract_resume_text(file):

    try:
        file.seek(0)

        reader = PyPDF2.PdfReader(file)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text.lower()

    except Exception as e:
        raise ValueError(
            f"Unable to read resume: {e}"
        )


# Detect skills in text
def extract_skills(text):

    text = text.lower()

    detected_skills = []

    for skill in SKILLS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            detected_skills.append(skill)

    return detected_skills


# Compare resume with job description
def analyze_job_match(resume_file, job_description):

    if not job_description or not job_description.strip():
        raise ValueError(
            "Please provide a job description."
        )

    resume_text = extract_resume_text(resume_file)

    if not resume_text.strip():
        raise ValueError(
            "No readable text found in the resume."
        )

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    if not job_skills:
        raise ValueError(
            "No recognized skills found in the job description."
        )

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    match_percentage = round(
        len(matched_skills) /
        len(job_skills) * 100
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }
