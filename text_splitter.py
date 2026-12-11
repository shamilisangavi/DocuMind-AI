
# text_splitter.py
# Day 3: Text preprocessing and chunking


def clean_text(text):
    """Clean extracted PDF text."""

    text = text.replace("\x00", " ")
    text = " ".join(text.split())

    return text


def split_text(text, chunk_size=500, chunk_overlap=50):
    """Split text into smaller overlapping chunks."""

    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Invalid chunk_overlap value")

    text = clean_text(text)

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - chunk_overlap

    return chunks


if __name__ == "__main__":

    from pdf_loader import load_pdf

    pdf_path = "data/pdfs/uploads/Smart_Farming_Roleplay_Report.pdf"

    text = load_pdf(pdf_path)

    chunks = split_text(text)

    print("Text Chunking Successful!")
    print("Total Characters:", len(text))
    print("Total Chunks:", len(chunks))

    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\n--- Chunk {i} ---")
        print(chunk[:200])
