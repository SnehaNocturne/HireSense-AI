
SKILL_RECOMMENDATIONS = {
    "python": "Practice Python fundamentals, OOP and problem-solving.",
    "machine learning": "Learn supervised and unsupervised learning algorithms.",
    "deep learning": "Study neural networks, CNNs and deep learning frameworks.",
    "tensorflow": "Learn TensorFlow model building and training.",
    "pytorch": "Practice building neural networks using PyTorch.",
    "pandas": "Practice data cleaning and manipulation using Pandas.",
    "numpy": "Learn arrays, broadcasting and numerical operations.",
    "sql": "Practice joins, subqueries and database queries.",
    "scikit-learn": "Build ML pipelines and practice model evaluation.",
    "natural language processing": "Study text preprocessing, embeddings and transformers.",
    "nlp": "Study text preprocessing, embeddings and transformers.",
    "git": "Learn branching, commits and version control workflows.",
    "github": "Practice GitHub repositories, pull requests and collaboration.",
    "java": "Practice Java OOP, collections and data structures.",
    "c++": "Practice C++ STL, OOP and problem-solving."
}


def recommend_skills(missing_skills):
    recommendations = []

    for skill in missing_skills:
        suggestion = SKILL_RECOMMENDATIONS.get(
            skill.lower(),
            f"Study {skill} and build a practical project demonstrating it."
        )

        recommendations.append({
            "skill": skill,
            "recommendation": suggestion
        })

    return recommendations


if __name__ == "__main__":
    missing = [
        "tensorflow",
        "sql",
        "deep learning",
        "docker"
    ]

    results = recommend_skills(missing)

    print("\n===== SKILL GAP ANALYSIS =====")

    for item in results:
        print(f"\nMissing Skill: {item['skill']}")
        print(f"Learning Recommendation: {item['recommendation']}")
