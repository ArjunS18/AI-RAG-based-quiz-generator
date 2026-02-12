from ingestion.parser.md_parser import MarkdownParser
from ingestion.parser.pdf_parser import PDFParser

def get_parser(filename):
    if filename.endswith(".md"):
        return MarkdownParser()
    elif filename.endswith(".pdf"):
        return PDFParser()
    else:
        raise ValueError("Unsupported file type")
