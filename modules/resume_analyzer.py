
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
    "communication", "git", "github", "excel"
]


# Career requirements
CAREER_SKILLS = {
    "Python Developer": [
        "python", "sql", "git", "django", "flask"
    ],

    "Data Scientist": [
        "python", "sql", "machine learning",
        "pandas", "numpy", "data analysis"
    ],

    "AI/ML Engineer": [
        "python", "machine learning",
        "deep learning", "tensorflow",
        "pytorch", "sql"
    ],

    "Web Developer": [
        "html", "css", "javascript",
        "react", "python", "git"
    ]
}


# Extract text from PDF resume
def extract_resume(file):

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


# Detect skills from resume
def detect_skills(text):

    text = text.lower()

    detected = []

    for skill in SKILLS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            detected.append(skill)

    return detected


# Analyze resume according to selected career
def analyze_resume(file, target_role):

    if target_role not in CAREER_SKILLS:
        raise ValueError("Invalid career selection")

    resume_text = extract_resume(file)

    if not resume_text.strip():
        raise ValueError(
            "No readable text found in the PDF resume."
        )

    detected_skills = detect_skills(resume_text)

    required_skills = CAREER_SKILLS[target_role]

    matched_skills = [
        skill for skill in required_skills
        if skill in detected_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in detected_skills
    ]

    score = round(
        len(matched_skills) /
        len(required_skills) * 100
    )

    return {
        "career": target_role,
        "detected_skills": detected_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "score": score
    }
