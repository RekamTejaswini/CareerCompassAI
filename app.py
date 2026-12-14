
import streamlit as st
import PyPDF2
import re

# PAGE CONFIGURATION
st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🎯",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.stButton>button {
    border-radius: 8px;
    background-color: #3157a4;
    color: white;
    width: 100%;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# SKILLS DATABASE
skills = [
    "python", "java", "c++", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "html", "css",
    "javascript", "react", "flask", "django",
    "streamlit", "pandas", "numpy",
    "tensorflow", "pytorch", "data analysis",
    "communication", "git", "github", "excel"
]

# CAREER SKILLS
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

# LEARNING ROADMAP
roadmaps = {
    "Python Developer": [
        ("Week 1", "Python Basics", "Variables, data types, loops and conditions", "Create a calculator using Python."),
        ("Week 2", "Functions and Data Structures", "Functions, lists, tuples and dictionaries", "Create a student marks management program."),
        ("Week 3", "Database and SQL", "SQL queries, tables and database operations", "Create a student database."),
        ("Week 4", "Web Development", "Flask or Django basics", "Build a simple web application."),
        ("Week 5", "Git and GitHub", "Version control and repositories", "Upload your project to GitHub.")
    ],
    "Data Scientist": [
        ("Week 1", "Python Fundamentals", "Python basics and functions", "Solve basic Python problems."),
        ("Week 2", "Data Analysis", "NumPy and Pandas", "Analyze a student dataset."),
        ("Week 3", "Data Visualization", "Matplotlib and charts", "Create charts from a dataset."),
        ("Week 4", "Machine Learning", "Regression and classification", "Build a prediction model."),
        ("Week 5", "Data Science Project", "Data cleaning and model evaluation", "Create a data analysis project.")
    ],
    "AI/ML Engineer": [
        ("Week 1", "Python Fundamentals", "Variables, loops and functions", "Build a Python mini project."),
        ("Week 2", "Mathematics and Data", "Statistics, NumPy and Pandas", "Analyze a sample dataset."),
        ("Week 3", "Machine Learning", "Supervised and unsupervised learning", "Build a classification model."),
        ("Week 4", "Deep Learning", "Neural networks and TensorFlow basics", "Build a simple neural network."),
        ("Week 5", "AI Project", "Model testing and implementation", "Build an AI prediction application.")
    ],
    "Web Developer": [
        ("Week 1", "HTML Basics", "Elements, forms and page structure", "Create a personal webpage."),
        ("Week 2", "CSS Styling", "Colors, layouts and responsive design", "Design a portfolio page."),
        ("Week 3", "JavaScript", "Variables, functions and events", "Create an interactive webpage."),
        ("Week 4", "React Basics", "Components, props and state", "Build a React application."),
        ("Week 5", "Project Development", "GitHub and project development", "Publish your portfolio project.")
    ]
}

# INTERVIEW QUESTIONS
interview_questions = {
    "Python Developer": [
        "What are the main features of Python?",
        "What is the difference between a list and tuple?",
        "What are functions in Python?",
        "Explain object-oriented programming.",
        "What is exception handling?"
    ],
    "Data Scientist": [
        "What is Data Science?",
        "What is supervised learning?",
        "What is data preprocessing?",
        "What is overfitting?",
        "What is Pandas?"
    ],
    "AI/ML Engineer": [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is the difference between AI and ML?",
        "What is a neural network?",
        "What is classification and regression?"
    ],
    "Web Developer": [
        "What is HTML?",
        "What is CSS?",
        "What is JavaScript?",
        "What is responsive web design?",
        "What is frontend and backend?"
    ]
}

# FUNCTIONS
def extract_resume(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text.lower()


def detect_skills(text):
    found = []

    for skill in skills:
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text.lower()):
            found.append(skill)

    return found


def recommend_careers(selected_skills):
    results = []

    for career, required in career_skills.items():
        matched = [
            s for s in required if s in selected_skills
        ]

        missing = [
            s for s in required if s not in selected_skills
        ]

        score = len(matched) / len(required) * 100

        results.append({
            "career": career,
            "score": score,
            "matched": matched,
            "missing": missing
        })

    return sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )


# SIDEBAR NAVIGATION
st.sidebar.title("🎯 CareerCompass AI")

page = st.sidebar.selectbox(
    "Choose a Module",
    [
        "Home",
        "Resume Analyzer",
        "Job Matcher",
        "Skill Gap Analyzer",
        "Career Recommendation",
        "Interview Preparation",
        "Learning Roadmap"
    ]
)


# MODULE 1: HOME
if page == "Home":

    st.title("🎯 CareerCompass AI")

    st.subheader(
        "Your Personal AI-Powered Career Guidance Platform"
    )

    st.markdown("""
    Welcome to CareerCompass AI!

    Discover your strengths, analyze your resume,
    explore career opportunities and build your future
    with personalized learning plans.
    """)

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Available Modules", "7")
    col2.metric("Career Paths", "4")
    col3.metric("Learning Plans", "4")
    col4.metric("Interview Questions", "20")

    st.divider()

    st.header("🚀 Explore Our Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📄 Resume Analyzer\n\nAnalyze your resume and identify your skills.")
        st.info("💼 Job Matcher\n\nCompare your resume with job descriptions.")
        st.info("📊 Skill Gap Analyzer\n\nIdentify missing skills for your target career.")
        st.info("🎯 Career Recommendation\n\nDiscover suitable career paths.")

    with col2:
        st.info("🎤 Interview Preparation\n\nPractice technical interview questions.")
        st.info("📚 Learning Roadmap\n\nFollow structured weekly learning plans.")
        st.info("🌟 Career Guidance\n\nExplore skills and opportunities for your future.")

    st.divider()

    st.subheader("💡 Our Goal")

    st.write(
        "To help students make informed career decisions "
        "through skill analysis, career recommendations "
        "and structured learning guidance."
    )


# MODULE 2: RESUME ANALYZER
elif page == "Resume Analyzer":

    st.title("📄 Resume Analyzer")

    career = st.selectbox(
        "Select Target Career",
        list(career_skills.keys())
    )

    file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        key="resume"
    )

    if file:
        try:
            text = extract_resume(file)

            if not text.strip():
                st.error("No readable text found.")

            else:
                detected = detect_skills(text)
                required = career_skills[career]

                matched = [s for s in required if s in detected]
                missing = [s for s in required if s not in detected]

                score = len(matched) / len(required) * 100

                st.success("Resume Analysis Completed!")
                st.metric("Skill Match", f"{score:.1f}%")
                st.progress(score / 100)

                st.subheader("Detected Skills")
                st.write(", ".join(detected) or "None")

                st.subheader("Matching Skills")
                st.success(", ".join(matched) or "None")

                st.subheader("Missing Skills")
                st.warning(", ".join(missing) or "None")

                st.caption("Keyword-based matching, not an official ATS score.")

        except Exception as e:
            st.error(f"Error: {e}")


# MODULE 3: JOB MATCHER
elif page == "Job Matcher":

    st.title("🎯 Job Description Matcher")

    file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        key="job"
    )

    description = st.text_area(
        "Paste Job Description",
        height=180
    )

    if st.button("Analyze Job Match"):

        if file is None or not description.strip():
            st.warning("Upload resume and enter job description.")

        else:
            try:
                resume_text = extract_resume(file)

                if not resume_text.strip():
                    st.error("No readable text found.")

                else:
                    resume_skills = detect_skills(resume_text)
                    job_skills = detect_skills(description)

                    if not job_skills:
                        st.warning("No recognized skills found.")

                    else:
                        matched = [s for s in job_skills if s in resume_skills]
                        missing = [s for s in job_skills if s not in resume_skills]

                        score = len(matched) / len(job_skills) * 100

                        st.success("Job Matching Completed!")
                        st.metric("Job Match", f"{score:.1f}%")
                        st.progress(score / 100)

                        st.subheader("Matching Skills")
                        st.write(", ".join(matched) or "None")

                        st.subheader("Missing Skills")
                        st.write(", ".join(missing) or "None")

            except Exception as e:
                st.error(str(e))


# MODULE 4: SKILL GAP ANALYZER
elif page == "Skill Gap Analyzer":

    st.title("📊 Skill Gap Analyzer")

    career = st.selectbox(
        "Select Target Career",
        list(career_skills.keys()),
        key="gap"
    )

    file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        key="gap_resume"
    )

    if file:
        try:
            text = extract_resume(file)

            if not text.strip():
                st.error("No readable text found.")

            else:
                detected = detect_skills(text)
                required = career_skills[career]

                available = [s for s in required if s in detected]
                missing = [s for s in required if s not in detected]

                coverage = len(available) / len(required) * 100
                gap = 100 - coverage

                st.success("Skill Gap Analysis Completed!")

                col1, col2 = st.columns(2)
                col1.metric("Skills You Have", len(available))
                col2.metric("Skills To Learn", len(missing))

                st.subheader("Skill Coverage")
                st.progress(coverage / 100)

                st.write(f"Coverage: {coverage:.1f}%")

                st.subheader("Existing Skills")
                st.write(", ".join(available) or "None")

                st.subheader("Missing Skills")
                st.write(", ".join(missing) or "None")

                st.metric("Skill Gap", f"{gap:.1f}%")

        except Exception as e:
            st.error(str(e))


# MODULE 5: CAREER RECOMMENDATION
elif page == "Career Recommendation":

    st.title("💼 Career Recommendation System")

    selected = st.multiselect(
        "Select Your Existing Skills",
        skills
    )

    if st.button("Recommend Careers"):

        if not selected:
            st.warning("Please select your skills.")

        else:
            results = recommend_careers(selected)

            st.success("Career Recommendations Generated!")

            for result in results:
                st.subheader(result["career"])

                st.metric("Skill Match", f'{result["score"]:.1f}%')
                st.progress(result["score"] / 100)

                st.write("Matching Skills:", ", ".join(result["matched"]) or "None")
                st.write("Skills To Learn:", ", ".join(result["missing"]) or "None")

                st.divider()


# MODULE 6: INTERVIEW PREPARATION
elif page == "Interview Preparation":

    st.title("🎤 Interview Preparation")

    career = st.selectbox(
        "Select Interview Role",
        list(interview_questions.keys())
    )

    question = st.selectbox(
        "Choose an Interview Question",
        interview_questions[career]
    )

    st.info(question)

    answer = st.text_area(
        "Write Your Answer",
        height=150
    )

    if st.button("Review My Answer"):

        if not answer.strip():
            st.warning("Please write your answer.")

        else:
            word_count = len(answer.split())

            st.success("Answer Submitted!")
            st.metric("Word Count", word_count)

            if word_count < 10:
                st.warning("Your answer is short. Add more explanation.")
            else:
                st.success("Good attempt! Check technical accuracy and clarity.")

            st.subheader("Improvement Tips")
            st.write("1. Explain the concept clearly.")
            st.write("2. Include a practical example.")
            st.write("3. Use correct technical terms.")
            st.write("4. Keep your answer structured.")

            st.caption("Feedback is based on answer length, not semantic AI evaluation.")


# MODULE 7: LEARNING ROADMAP
elif page == "Learning Roadmap":

    st.title("📚 Personalized Learning Roadmap")

    st.write(
        "Choose your career goal and follow your weekly learning plan."
    )

    career = st.selectbox(
        "Select Target Career",
        list(roadmaps.keys())
    )

    st.subheader(f"Learning Plan: {career}")

    completed = 0
    roadmap = roadmaps[career]

    for week, topic, description, task in roadmap:

        with st.expander(f"{week} - {topic}"):

            st.write("**Topics to Learn:**")
            st.write(description)

            st.write("**Practical Task:**")
            st.info(task)

            if st.checkbox(
                f"Mark {week} as Completed",
                key=f"{career}_{week}"
            ):
                completed += 1

    progress = completed / len(roadmap)

    st.subheader("Your Learning Progress")
    st.progress(progress)

    st.metric(
        "Completed Weeks",
        f"{completed}/{len(roadmap)}"
    )

    if completed == len(roadmap):
        st.success("Congratulations! Roadmap Completed!")

    else:
        st.info("Keep learning and complete your weekly tasks.")
