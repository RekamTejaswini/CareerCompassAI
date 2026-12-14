
LEARNING_ROADMAPS = {
    "Python Developer": [
        {
            "week": "Week 1",
            "topic": "Python Basics",
            "description": "Learn variables, data types, loops and conditions.",
            "task": "Create a simple calculator."
        },
        {
            "week": "Week 2",
            "topic": "Functions and Data Structures",
            "description": "Learn functions, lists, tuples and dictionaries.",
            "task": "Create a student marks management program."
        },
        {
            "week": "Week 3",
            "topic": "Database and SQL",
            "description": "Learn SQL queries and database operations.",
            "task": "Create a student database."
        },
        {
            "week": "Week 4",
            "topic": "Web Development",
            "description": "Learn Flask or Django basics.",
            "task": "Build a simple web application."
        },
        {
            "week": "Week 5",
            "topic": "Git and GitHub",
            "description": "Learn version control and repositories.",
            "task": "Upload your project to GitHub."
        }
    ],

    "Data Scientist": [
        {
            "week": "Week 1",
            "topic": "Python Fundamentals",
            "description": "Learn Python basics and functions.",
            "task": "Solve basic Python problems."
        },
        {
            "week": "Week 2",
            "topic": "Data Analysis",
            "description": "Learn NumPy and Pandas.",
            "task": "Analyze a student dataset."
        },
        {
            "week": "Week 3",
            "topic": "Data Visualization",
            "description": "Learn Matplotlib and charts.",
            "task": "Create charts using a dataset."
        },
        {
            "week": "Week 4",
            "topic": "Machine Learning",
            "description": "Learn regression and classification.",
            "task": "Build a prediction model."
        },
        {
            "week": "Week 5",
            "topic": "Data Science Project",
            "description": "Learn data cleaning and model evaluation.",
            "task": "Create a data analysis project."
        }
    ],

    "AI/ML Engineer": [
        {
            "week": "Week 1",
            "topic": "Python Fundamentals",
            "description": "Learn variables, loops and functions.",
            "task": "Build a Python mini project."
        },
        {
            "week": "Week 2",
            "topic": "Mathematics and Data",
            "description": "Learn statistics, NumPy and Pandas.",
            "task": "Analyze a sample dataset."
        },
        {
            "week": "Week 3",
            "topic": "Machine Learning",
            "description": "Learn supervised and unsupervised learning.",
            "task": "Build a classification model."
        },
        {
            "week": "Week 4",
            "topic": "Deep Learning",
            "description": "Learn neural networks and TensorFlow basics.",
            "task": "Build a simple neural network."
        },
        {
            "week": "Week 5",
            "topic": "AI Project",
            "description": "Learn model testing and implementation.",
            "task": "Build an AI prediction application."
        }
    ],

    "Web Developer": [
        {
            "week": "Week 1",
            "topic": "HTML Basics",
            "description": "Learn elements, forms and page structure.",
            "task": "Create a personal webpage."
        },
        {
            "week": "Week 2",
            "topic": "CSS Styling",
            "description": "Learn colors, layouts and responsive design.",
            "task": "Design a portfolio page."
        },
        {
            "week": "Week 3",
            "topic": "JavaScript",
            "description": "Learn variables, functions and events.",
            "task": "Create an interactive webpage."
        },
        {
            "week": "Week 4",
            "topic": "React Basics",
            "description": "Learn components, props and state.",
            "task": "Build a React application."
        },
        {
            "week": "Week 5",
            "topic": "Project Development",
            "description": "Learn GitHub and project development.",
            "task": "Publish your portfolio project."
        }
    ]
}


def get_learning_roadmap(career):

    return LEARNING_ROADMAPS.get(career, [])


def calculate_progress(completed_weeks, total_weeks):

    if total_weeks <= 0:
        return 0

    completed_weeks = max(
        0, min(completed_weeks, total_weeks)
    )

    return round(
        completed_weeks / total_weeks * 100
    )
