import fitz  # PyMuPDF


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF file.
    """

    text = ""

    try:
        pdf = fitz.open(
            stream=uploaded_file.read(),
            filetype="pdf"
        )

        for page in pdf:
            text += page.get_text()

        pdf.close()

    except Exception as e:
        text = f"Error reading PDF: {e}"

    return text