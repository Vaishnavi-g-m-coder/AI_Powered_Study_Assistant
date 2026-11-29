from pypdf import PdfReader
from io import BytesIO

def extract_text_from_pdf(uploaded_file):
    pdf = PdfReader(BytesIO(uploaded_file.getvalue()))

    extracted_text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text.strip()