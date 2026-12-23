# HireSense-AI 🎯

### AI-Powered Resume Analyzer & Job Matcher

HireSense-AI is a Python-based application that analyzes PDF resumes, extracts technical skills, compares candidate profiles against job descriptions, and provides personalized skill-gap and resume-improvement recommendations.

## 🚀 Features

- **PDF Resume Parsing:** Extract text from uploaded PDF resumes.
- **Skill Extraction:** Identify technical skills and categorize them.
- **Resume Analysis:** Analyze resume content and detected skills.
- **Job Matching:** Compare resume skills against job requirements.
- **Semantic Similarity:** Use Sentence Transformers to measure textual similarity.
- **Skill Gap Analysis:** Identify missing skills and suggest learning resources.
- **Resume Feedback:** Detect missing resume sections and provide improvement suggestions.
- **Interactive Dashboard:** Explore analysis results through a Streamlit interface.

## 🛠️ Tech Stack

- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- PyTorch
- NumPy
- Pandas
- Regular Expressions (Regex)

## 📁 Project Structure

```text
HireSense-AI/
│
├── app.py
├── requirements.txt
│
└── src/
    ├── text_preprocessing.py
    ├── resume_parser.py
    ├── skill_extractor.py
    ├── resume_analyzer.py
    ├── job_matcher.py
    ├── semantic_matcher.py
    ├── skill_recommender.py
    ├── resume_feedback.py
    └── style.py
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/HireSense-AI.git
cd HireSense-AI
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it:

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
streamlit run app.py
```

6. Open the local URL displayed in your terminal.

## 🧠 How It Works

1. Upload a PDF resume.
2. Extract and preprocess resume text.
3. Identify technical skills.
4. Paste a job description.
5. Calculate keyword-based skill matching.
6. Calculate semantic similarity using a pretrained Sentence Transformer.
7. Generate skill-gap recommendations.
8. Display resume improvement suggestions.

## ⚠️ Limitations

- Skill extraction currently uses a predefined rule-based dictionary.
- Job skill matching relies on exact keyword matches.
- Semantic similarity measures overall textual similarity, not verified job qualification.
- Resume feedback uses rule-based section detection.
- Scanned PDFs may require OCR support.

## 🔮 Future Improvements

- Named Entity Recognition for better skill extraction.
- More advanced semantic job matching.
- AI-generated resume improvement suggestions.
- Job recommendation system.
- Resume scoring and analytics.
- Deployment through Streamlit Community Cloud.

## 👩‍💻 Author

**Sneha Sharma**

GitHub: [https://github.com/SnehaNocturne](https://github.com/SnehaNocturne)


⭐ If you find this project useful, consider giving it a star!
