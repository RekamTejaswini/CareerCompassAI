
QUESTION_BANK = {
    "Python Developer": [
        "What are Python's main features?",
        "What is the difference between a list and a tuple?",
        "What are functions in Python?",
        "What is object-oriented programming?",
        "What is exception handling?"
    ],
    "Data Scientist": [
        "What is data analysis?",
        "What is the difference between supervised and unsupervised learning?",
        "What is a Pandas DataFrame?",
        "What is overfitting?",
        "What is data preprocessing?"
    ],
    "AI/ML Engineer": [
        "What is machine learning?",
        "What is the difference between AI and ML?",
        "What is a neural network?",
        "What is deep learning?",
        "What is model training?"
    ],
    "Web Developer": [
        "What is HTML?",
        "What is CSS used for?",
        "What is JavaScript?",
        "What is the difference between frontend and backend?",
        "What is an API?"
    ]
}


def get_interview_questions(career):
    return QUESTION_BANK.get(
        career,
        [
            "Tell me about yourself.",
            "What are your technical strengths?",
            "Describe a project you have completed.",
            "How do you solve problems?",
            "Why are you interested in this role?"
        ]
    )


def evaluate_answer(answer):
    answer = answer.strip()

    if not answer:
        return {
            "word_count": 0,
            "feedback": "Please enter an answer."
        }

    word_count = len(answer.split())

    if word_count < 20:
        feedback = "Try to provide more details and examples."
    elif word_count < 50:
        feedback = "Good attempt. Add a practical example to improve your answer."
    else:
        feedback = "Good answer length. Keep your explanation clear and relevant."

    return {
        "word_count": word_count,
        "feedback": feedback
    }
