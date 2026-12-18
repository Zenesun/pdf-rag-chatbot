import pymupdf


def extract_text_from_pdf(pdf_bytes: bytes):
    extracted_pages = []

    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as document:
        for page_number, page in enumerate(document, start=1):
            extracted_pages.append({
                "page": page_number,
                "text": page.get_text()
            })

    return extracted_pages


def has_extractable_text(extracted_pages):
    return any(page["text"].strip() for page in extracted_pages)