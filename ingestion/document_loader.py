from pypdf import PdfReader
from pathlib import Path

def load_pdf(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("File not found")

    if path.suffix.lower() != ".pdf":
        raise ValueError("File type not supported")

    reader = PdfReader(file_path)
    pages_text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            pages_text.append(page_text)

    full_text = "\n".join(pages_text)
    return full_text

