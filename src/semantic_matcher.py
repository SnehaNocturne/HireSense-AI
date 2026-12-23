
from sentence_transformers import SentenceTransformer, util

# Load a pretrained sentence embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    resume_embedding = model.encode(
        resume_text,
        convert_to_tensor=True
    )

    job_embedding = model.encode(
        job_description,
        convert_to_tensor=True
    )

    similarity = util.cos_sim(
        resume_embedding,
        job_embedding
    ).item()

    # Convert cosine similarity to a percentage
    score = max(0, min(100, similarity * 100))

    return round(score, 2)


if __name__ == "__main__":

    resume = """
    Python developer with experience in machine learning,
    data analysis, pandas, numpy and natural language processing.
    """

    job = """
    We need an AI engineer with Python programming,
    machine learning, data science and NLP knowledge.
    """

    score = calculate_semantic_similarity(resume, job)

    print("\n===== SEMANTIC MATCH REPORT =====")
    print("Semantic Similarity:", score, "%")
