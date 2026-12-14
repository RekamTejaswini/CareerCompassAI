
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


def analyze_skill_gap(selected_skills, target_career):

    if target_career not in CAREER_SKILLS:
        raise ValueError("Invalid career selection.")

    selected_skills = [
        skill.lower() for skill in selected_skills
    ]

    required_skills = CAREER_SKILLS[target_career]

    existing_skills = [
        skill for skill in required_skills
        if skill in selected_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in selected_skills
    ]

    coverage = round(
        len(existing_skills) / len(required_skills) * 100
    )

    gap_percentage = 100 - coverage

    return {
        "career": target_career,
        "existing_skills": existing_skills,
        "missing_skills": missing_skills,
        "coverage": coverage,
        "gap_percentage": gap_percentage
    }
