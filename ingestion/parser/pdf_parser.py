from ingestion.parser.base_parser import BaseParser
import pdfplumber
import io

class PDFParser(BaseParser):
    def parse(self, file_bytes: bytes) -> str:
        text = ""
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text


'''
from ingestion.parser.base_parser import BaseParser
from pypdf import PdfReader
import io

class PDFParser(BaseParser):
    def parse(self, file_bytes: bytes) -> str:
        reader = PdfReader(io.BytesIO(file_bytes))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
'''