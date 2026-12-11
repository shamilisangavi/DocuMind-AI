# pdf_loader.py
# Day 2: PDF loading and text extraction

from PyPDF2 import PdfReader


def load_pdf(file_path):
    """Extract text from a PDF file."""

    try:
        reader = PdfReader(file_path)

        extracted_text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        if not extracted_text.strip():
            print("Warning: No readable text found in PDF.")

        return extracted_text

    except Exception as error:
        print("PDF Loading Error:", error)
        return ""


if __name__ == "__main__":
    print("PDF Loader module is ready!")
