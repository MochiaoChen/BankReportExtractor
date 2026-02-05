import pdfplumber
import os

def load_pdf_content(filepath: str) -> str:
    """
    Reads a PDF file and extracts text from all pages.
    Since we have a large context window (1M tokens), we extract everything.
    """
    print(f"Loading PDF: {os.path.basename(filepath)}...")
    full_text = []
    
    try:
        with pdfplumber.open(filepath) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    full_text.append(f"--- Page {i+1} ---\n{text}")
                
                # Optional: Extract tables if needed, but for LLM, raw text is often enough
                # checks for tables can be added here if text extraction is poor
                
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return ""

    return "\n".join(full_text)
