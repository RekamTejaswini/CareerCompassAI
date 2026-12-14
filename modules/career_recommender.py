
def recommend_careers(selected_skills):

    career_skills = {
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

    results = []

    for career, required in career_skills.items():

        matched = [
            skill for skill in required
            if skill in selected_skills
        ]

        score = round(
            len(matched) / len(required) * 100
        )

        results.append({
            "career": career,
            "score": score,
            "matched": matched,
            "missing": [
                skill for skill in required
                if skill not in selected_skills
            ]
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results
