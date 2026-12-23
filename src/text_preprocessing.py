
import re
import string


def clean_text(text):
    """
    Clean extracted resume text for NLP processing.
    """

    if not isinstance(text, str):
        return ""

    # Convert text to lowercase
    text = text.lower()

    # Remove email addresses
    text = re.sub(
        r'\S+@\S+\.\S+',
        ' ',
        text
    )

    # Remove URLs
    text = re.sub(
        r'https?://\S+|www\.\S+',
        ' ',
        text
    )

    # Remove unnecessary special characters
    text = re.sub(
        r'[^a-z0-9+#.\s]',
        ' ',
        text
    )

    # Normalize multiple spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def tokenize_text(text):
    """
    Convert cleaned text into individual tokens.
    """

    cleaned = clean_text(text)

    return cleaned.split()


def remove_stopwords(tokens):
    """
    Remove common English words while preserving
    important technical terms.
    """

    stopwords = {
        "the", "is", "at", "which", "on",
        "and", "a", "an", "to", "of",
        "in", "for", "with", "as", "by",
        "this", "that", "from", "are", "was"
    }

    return [
        word for word in tokens
        if word not in stopwords
    ]


if __name__ == "__main__":

    sample_resume = """
    Sneha Sharma is a Python Developer.
    Skilled in Machine Learning, Java,
    Data Science and Artificial Intelligence.
    """

    cleaned = clean_text(sample_resume)
    tokens = tokenize_text(sample_resume)
    filtered = remove_stopwords(tokens)

    print("Original Text:")
    print(sample_resume)

    print("\nCleaned Text:")
    
    print(cleaned)

    print("\nTokens:")
    print(tokens)

    print("\nFiltered Tokens:")
    print(filtered)
