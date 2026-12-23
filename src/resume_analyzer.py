
from src.text_preprocessing import clean_text
from src.skill_extractor import extract_skills


def analyze_resume(resume_text):
    if not isinstance(resume_text, str) or not resume_text.strip():
        return {
            "cleaned_text": "",
            "skills": {},
            "total_skills": 0
        }

    cleaned_text = clean_text(resume_text)
    skills = extract_skills(cleaned_text)

    total_skills = sum(len(items) for items in skills.values())

    return {
        "cleaned_text": cleaned_text,
        "skills": skills,
        "total_skills": total_skills
    }


if __name__ == "__main__":
    sample_resume = """
    Python developer with knowledge of Machine Learning.
    Experienced with Pandas, NumPy, Scikit-learn,
    SQL, GitHub and Streamlit.
    Interested in NLP and Deep Learning.
    """

    result = analyze_resume(sample_resume)

    print("\n===== HIR​​ESENSE AI RESUME ANALYSIS =====")
    print("\nTotal skills found:", result["total_skills"])

    print("\nExtracted Skills:")
    for category, skills in result["skills"].items():
        print(f"\n{category}:")
        for skill in skills:
            print("-", skill)
