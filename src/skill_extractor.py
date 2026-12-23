
import re

SKILL_DATABASE = {
    "Programming Languages": [
        "python", "java", "c++", "c", "javascript",
        "sql", "r"
    ],
    "Machine Learning": [
        "machine learning", "deep learning",
        "scikit-learn", "tensorflow", "pytorch",
        "random forest", "regression",
        "classification", "neural networks"
    ],
    "Data Science": [
        "data science", "pandas", "numpy",
        "matplotlib", "data analysis",
        "data visualization"
    ],
    "AI and NLP": [
        "artificial intelligence", "nlp",
        "natural language processing",
        "computer vision", "transformers"
    ],
    "Tools": [
        "git", "github", "docker",
        "streamlit", "jupyter", "mysql"
    ]
}


def extract_skills(text):
    if not isinstance(text, str):
        return {}

    text = text.lower()
    extracted = {}

    for category, skills in SKILL_DATABASE.items():
        found = []

        for skill in skills:
            pattern = (
                r"(?<![a-z0-9+#])"
                + re.escape(skill)
                + r"(?![a-z0-9+#])"
            )

            if re.search(pattern, text):
                found.append(skill)

        if found:
            extracted[category] = found

    return extracted


def display_skills(skills):
    if not skills:
        print("No skills found.")
        return

    print("\nEXTRACTED SKILLS")

    for category, items in skills.items():
        print(f"\n{category}:")
        for skill in items:
            print(f" - {skill}")


if __name__ == "__main__":

    sample_resume = """
    Python developer with knowledge of Machine Learning.
    Experienced with Pandas, NumPy, Scikit-learn,
    SQL, GitHub and Streamlit.
    Interested in NLP and Deep Learning.
    """

    results = extract_skills(sample_resume)
    display_skills(results)
