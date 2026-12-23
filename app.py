
import html
import streamlit as st

from src.style import load_custom_css
from src.resume_parser import extract_text_from_pdf
from src.resume_analyzer import analyze_resume
from src.job_matcher import match_resume_to_job
from src.semantic_matcher import calculate_semantic_similarity
from src.skill_recommender import recommend_skills
from src.resume_feedback import analyze_resume_quality


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HireSense AI | Resume Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_custom_css()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def render_skill_tags(skills, color="blue"):
    if not skills:
        st.write("None found.")
        return

    tags = "".join(
        f'<span class="skill-tag {color}">{html.escape(str(skill).title())}</span>'
        for skill in skills
    )

    st.markdown(
        f'<div class="skill-container">{tags}</div>',
        unsafe_allow_html=True
    )


def render_section(title, description=None):
    st.markdown(
        f'<div class="section-heading">'
        f'<h3>{title}</h3>'
        f'<p>{description or ""}</p>'
        f'</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">✦</div>
            <div>
                <h2>HireSense<span>.AI</span></h2>
                <p>RESUME INTELLIGENCE</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### Navigation")
    st.markdown(
        """
        <div class="nav-item active">⌂ &nbsp; Dashboard</div>
        <div class="nav-item">◈ &nbsp; Resume Analysis</div>
        <div class="nav-item">✧ &nbsp; Skill Insights</div>
        <div class="nav-item">▤ &nbsp; Resume Feedback</div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### About HireSense")
    st.caption(
        "An intelligent resume analysis tool that helps "
        "you understand job alignment and identify skill gaps."
    )

    st.markdown("---")
    st.markdown(
        '<div class="sidebar-footer">BUILT WITH PYTHON & STREAMLIT</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">✦ YOUR CAREER, WITH CLARITY</div>
        <h1>Make your next move<br>with <span>confidence.</span></h1>
        <p>
            Analyze your resume, discover skill gaps, and understand
            how closely your profile aligns with your target role.
        </p>
        <div class="hero-bottom">
            <span>◉ Resume intelligence</span>
            <span>✧ Semantic analysis</span>
            <span>↗ Career insights</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# INPUT WORKSPACE
# --------------------------------------------------

render_section(
    "01 / Start your analysis",
    "Upload your resume and provide the job description you want to target."
)

left, right = st.columns([0.9, 1.1], gap="large")

with left:
    with st.container(border=True):
        st.markdown("#### 📄 Your resume")
        st.caption("Upload a PDF version of your latest resume.")

        uploaded_file = st.file_uploader(
            "Choose your resume",
            type=["pdf"],
            label_visibility="collapsed"
        )

        if uploaded_file:
            st.success(f"✓ {uploaded_file.name}")
        else:
            st.info("PDF format supported")


with right:
    with st.container(border=True):
        st.markdown("#### 💼 Target job description")
        st.caption("Paste the job requirements for your target role.")

        job_description = st.text_area(
            "Job description",
            height=145,
            placeholder=(
                "Paste the job description here...\n\n"
                "Example: We are looking for a Python developer "
                "with experience in machine learning, SQL..."
            ),
            label_visibility="collapsed"
        )


st.markdown("")

analyze_button = st.button(
    "✦  Analyze my resume",
    type="primary",
    use_container_width=True
)


# --------------------------------------------------
# ANALYSIS PROCESSING
# --------------------------------------------------

if analyze_button:

    if uploaded_file is None:
        st.error("Please upload your resume in PDF format.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            with st.spinner("Analyzing your resume and matching skills..."):

                resume_text = extract_text_from_pdf(uploaded_file)

                if not resume_text:
                    st.error(
                        "Could not extract text from this PDF. "
                        "Please try another text-based PDF."
                    )
                    st.session_state.pop("analysis_results", None)

                else:
                    analysis = analyze_resume(resume_text)

                    match = match_resume_to_job(
                        resume_text,
                        job_description
                    )

                    semantic_score = calculate_semantic_similarity(
                        resume_text,
                        job_description
                    )

                    recommendations = recommend_skills(
                        match["missing_skills"]
                    )

                    quality = analyze_resume_quality(resume_text)

                    st.session_state["analysis_results"] = {
                        "analysis": analysis,
                        "match": match,
                        "semantic_score": semantic_score,
                        "recommendations": recommendations,
                        "quality": quality
                    }

                    st.success("Your analysis is ready!")

        except Exception as error:
            st.error(f"Something went wrong during analysis: {error}")


# --------------------------------------------------
# RESULTS DASHBOARD
# --------------------------------------------------

results = st.session_state.get("analysis_results")

if results:

    analysis = results["analysis"]
    match = results["match"]
    semantic_score = results["semantic_score"]
    recommendations = results["recommendations"]
    quality = results["quality"]

    st.markdown("---")

    st.markdown(
        """
        <div class="results-heading">
            <div class="hero-label">✦ ANALYSIS COMPLETE</div>
            <h2>Your career insights</h2>
            <p>Here's what we found in your resume.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # METRIC CARDS

    render_section("02 / Your performance", "A quick overview of your resume.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Skills identified",
            analysis["total_skills"],
            help="Number of skills identified by the current skill extractor."
        )

    with col2:
        st.metric(
            "Keyword match",
            f'{match["match_percentage"]}%',
            help="Based on exact skill keyword matching."
        )

    with col3:
        st.metric(
            "Semantic similarity",
            f"{semantic_score}%",
            help="Text similarity between the resume and job description. Not a verified qualification score."
        )

    with col4:
        st.metric(
            "Resume word count",
            quality["word_count"]
        )

    # MATCH ANALYSIS

    st.markdown("---")
    render_section(
        "03 / Job compatibility",
        "Explore the skills that overlap with your target job."
    )

    match_col, semantic_col = st.columns(2, gap="large")

    with match_col:
        with st.container(border=True):
            st.markdown("#### Keyword skill match")
            st.markdown(
                f'<div class="score-number">{match["match_percentage"]}%</div>',
                unsafe_allow_html=True
            )
            st.progress(
                max(0.0, min(1.0, float(match["match_percentage"]) / 100))
            )
            st.caption("Exact keyword-based skill matching")

    with semantic_col:
        with st.container(border=True):
            st.markdown("#### Semantic text similarity")
            st.markdown(
                f'<div class="score-number">{semantic_score}%</div>',
                unsafe_allow_html=True
            )
            st.progress(
                max(0.0, min(1.0, float(semantic_score) / 100))
            )
            st.caption("Sentence Transformer text similarity")

    # MATCHED AND MISSING SKILLS

    skill_col1, skill_col2 = st.columns(2, gap="large")

    with skill_col1:
        with st.container(border=True):
            st.markdown("#### ✓ Matched skills")
            st.caption("Skills found in both your resume and job requirements.")
            render_skill_tags(match["matched_skills"], "green")

    with skill_col2:
        with st.container(border=True):
            st.markdown("#### ↗ Missing skills")
            st.caption("Job-related skills not identified in your resume.")
            render_skill_tags(match["missing_skills"], "purple")

    # SKILL BREAKDOWN

    st.markdown("---")
    render_section(
        "04 / Your skill portfolio",
        "Skills identified in your uploaded resume, grouped by category."
    )

    for category, skills in analysis["skills"].items():
        with st.expander(f"✦ {category} — {len(skills)} skills"):
            render_skill_tags(skills, "blue")

    # RECOMMENDATIONS

    st.markdown("---")
    render_section(
        "05 / Your learning roadmap",
        "Explore suggested areas to work on based on the identified skill gaps."
    )

    if recommendations:
        for item in recommendations:
            with st.container(border=True):
                st.markdown(f"#### ✧ {item['skill'].title()}")
                st.write(item["recommendation"])
    else:
        st.success("No missing skills were identified by the current matcher.")

    # RESUME FEEDBACK

    st.markdown("---")
    render_section(
        "06 / Resume improvement",
        "Review the sections detected in your resume and areas that may need attention."
    )

    feedback_col1, feedback_col2 = st.columns(2, gap="large")

    with feedback_col1:
        with st.container(border=True):
            st.markdown("#### ✓ Sections identified")

            if quality["found_sections"]:
                for section in quality["found_sections"]:
                    st.markdown(f"✓ {section}")
            else:
                st.write("No standard sections detected.")

    with feedback_col2:
        with st.container(border=True):
            st.markdown("#### ↗ Sections to consider")

            if quality["missing_sections"]:
                for section in quality["missing_sections"]:
                    st.markdown(f"• {section}")
            else:
                st.success("All checked sections are present!")

    st.markdown("#### 💡 Improvement suggestions")

    if quality["suggestions"]:
        for suggestion in quality["suggestions"]:
            st.info(suggestion)
    else:
        st.success("No additional suggestions from the current feedback checks.")

    st.markdown("---")

    st.markdown(
        """
        <div class="footer">
            <h3>HireSense<span>.AI</span></h3>
            <p>Understand your strengths. Identify your gaps. Move forward.</p>
            <small>AI-assisted insights · Always review your resume manually</small>
        </div>
        """,
        unsafe_allow_html=True
    )
