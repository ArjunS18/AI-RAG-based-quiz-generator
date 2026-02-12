class BaseParser:
    def parse(self, file_bytes: bytes) -> str:
        raise NotImplementedError
