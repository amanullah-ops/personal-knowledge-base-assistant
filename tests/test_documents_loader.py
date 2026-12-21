from ingestion.document_loader import load_pdf

file_path = "../data/documents/Document.pdf"
file_path2 = "../data/documents/non_existing_Document.pdf"
file_path3 = "../data/documents/test_text_file.txt"

file_paths = [file_path, file_path2, file_path3]


for file_path in file_paths:
    try:
        document = load_pdf(file_path)
        print(document)

    except ValueError as e:
        print(e)
    except FileNotFoundError as e:
        print(e)