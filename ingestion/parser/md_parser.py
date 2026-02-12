from ingestion.parser.base_parser import BaseParser

class MarkdownParser(BaseParser):
    def parse(self, file_bytes: bytes) -> str:
        text = file_bytes.decode("utf-8")
        return text.replace("#", "").replace("*", "")
