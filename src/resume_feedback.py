
import re

REQUIRED_SECTIONS = {
    "Contact Information": [
        "email", "phone", "linkedin", "github"
    ],
    "Education": [
        "education", "academic", "university"
    ],
    "Skills": [
        "skills", "technical skills"
    ],
    "Projects": [
        "projects", "project experience"
    ],
    "Experience": [
        "experience", "internship", "work experience"
    ],
    "Certifications": [
        "certifications", "certificates"
    ]
}


def analyze_resume_quality(resume_text):
    text = resume_text.lower()

    found_sections = []
    missing_sections = []

    for section, keywords in REQUIRED_SECTIONS.items():
        if any(keyword in text for keyword in keywords):
            found_sections.append(section)
        else:
            missing_sections.append(section)

    suggestions = []

    if "Contact Information" in missing_sections:
        suggestions.append(
            "Add professional contact details, LinkedIn and GitHub links."
        )

    if "Education" in missing_sections:
        suggestions.append(
            "Add your degree, university, graduation year and CGPA."
        )

    if "Skills" in missing_sections:
        suggestions.append(
            "Include relevant technical skills such as Python, SQL and ML."
        )

    if "Projects" in missing_sections:
        suggestions.append(
            "Add practical projects with technologies and measurable results."
        )

    if "Experience" in missing_sections:
        suggestions.append(
            "Include internships, work experience or relevant practical experience."
        )

    if "Certifications" in missing_sections:
        suggestions.append(
            "Add relevant certifications if you have completed any."
        )

    word_count = len(re.findall(r"\b\w+\b", resume_text))

    if word_count < 150:
        suggestions.append(
            "Your resume appears short. Add relevant details where appropriate."
        )

    if word_count > 900:
        suggestions.append(
            "Consider making your resume more concise and focused."
        )

    return {
        "found_sections": found_sections,
        "missing_sections": missing_sections,
        "word_count": word_count,
        "suggestions": suggestions
    }


if __name__ == "__main__":
    sample_resume = """
    Python Developer
    email: example@gmail.com
    Education: B.Tech Computer Science
    Skills: Python, Machine Learning, SQL
    Projects: Resume Analyzer
    """

    result = analyze_resume_quality(sample_resume)

    print("\n===== RESUME QUALITY REPORT =====")
    print("Word Count:", result["word_count"])

    print("\nFound Sections:")
    for section in result["found_sections"]:
        print("-", section)

    print("\nMissing Sections:")
    for section in result["missing_sections"]:
        print("-", section)

    print("\nImprovement Suggestions:")
    for suggestion in result["suggestions"]:
        print("-", suggestion)
