import re
from pypdf import PdfReader

def extract_text_from_pdf(pdf_file) -> str:
    """PDF madhun text extract karto aani extra spaces kadhto."""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return clean_text(text)

def clean_text(text: str) -> str:
    """Extra spaces aani unwanted symbols clean karto."""
    text = re.sub(r'\s+', ' ', text)
    return text.strip()