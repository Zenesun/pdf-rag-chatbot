import re
from bisect import bisect_right

from langchain_text_splitters import RecursiveCharacterTextSplitter

PAGE_SEPARATOR = "\n"


def split_text_into_chunks(extracted_pages: list[dict]):
    # Join all pages into one text and remember where each page starts
    full_text = ""
    page_start_offsets = []
    page_numbers = []

    for page in extracted_pages:
        # Strip the page, then turn blank lines inside it into single line breaks.
        # The splitter treats "\n\n" as its strongest split point, so blank lines
        # (e.g. around formulas) would produce tiny isolated chunks without overlap.
        page_text = re.sub(r"\n\s*\n+", "\n", page["text"].strip())

        # Empty pages add nothing to the text
        if not page_text:
            continue

        page_start_offsets.append(len(full_text))
        page_numbers.append(page["page"])
        full_text += page_text + PAGE_SEPARATOR

    # Returns the page number for a character position in full_text
    def page_at(offset: int) -> int:
        position = bisect_right(page_start_offsets, offset) - 1
        return page_numbers[max(position, 0)]

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True  # saves the start position of each chunk in metadata
    )

    # Split the whole document at once, so chunks can cross page boundaries
    documents = text_splitter.create_documents([full_text])

    chunks = []

    for chunk_index, document in enumerate(documents):
        start = document.metadata["start_index"]
        end = start + len(document.page_content) - 1

        chunks.append({
            "chunk_index": chunk_index,
            "page_start": page_at(start),
            "page_end": page_at(end),
            "text": document.page_content
        })

    return chunks