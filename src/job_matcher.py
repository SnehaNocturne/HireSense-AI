
from src.skill_extractor import extract_skills


def match_resume_to_job(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    resume_set = {
        skill
        for skills in resume_skills.values()
        for skill in skills
    }

    job_set = {
        skill
        for skills in job_skills.values()
        for skill in skills
    }

    if not job_set:
        return {
            "match_percentage": 0,
            "matched_skills": [],
            "missing_skills": []
        }

    matched = sorted(resume_set & job_set)
    missing = sorted(job_set - resume_set)

    percentage = (len(matched) / len(job_set)) * 100

    return {
        "match_percentage": round(percentage, 2),
        "matched_skills": matched,
        "missing_skills": missing
    }


if __name__ == "__main__":
    resume = """
    Python developer with Machine Learning knowledge.
    Experienced in Pandas, NumPy, SQL and Scikit-learn.
    """

    job = """
    Looking for a Python developer with Machine Learning,
    Pandas, NumPy, SQL, TensorFlow and Deep Learning skills.
    """

    result = match_resume_to_job(resume, job)

    print("\n===== JOB MATCH REPORT =====")
    print("Match Percentage:", result["match_percentage"], "%")
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
