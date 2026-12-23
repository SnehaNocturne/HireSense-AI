
import fitz


def extract_text_from_pdf(file):
    """Extract text from an uploaded PDF resume."""

    text = ""

    try:
        pdf = fitz.open(stream=file.read(), filetype="pdf")

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text.strip()

    except Exception as error:
        print(f"PDF extraction error: {error}")
        return ""
