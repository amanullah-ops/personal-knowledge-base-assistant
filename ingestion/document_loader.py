from pypdf import PdfReader
from pypdf.errors import PdfReadError, FileNotDecryptedError
from pathlib import Path

def load_pdf(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("File not found")

    if path.suffix.lower() != ".pdf":
        raise ValueError("File type not supported")

    reader = PdfReader(path)
    pages_text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            pages_text.append(page_text)

    if not pages_text:
        raise ValueError("No text found")

    full_text = "\n".join(pages_text)
    return full_text




