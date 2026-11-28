from langchain_core.documents import Document
from langchain_core.document_loaders import BaseLoader
from typing import Iterator
import os


class CustomTextLoader(BaseLoader):
    """커스텀 텍스트 로더"""

    def __init__(self, directory: str, encoding: str = "utf-8"):
        self.directory = directory
        self.encoding = encoding

    def lazy_load(self) -> Iterator[Document]:
        for filename in os.listdir(self.directory):
            if filename.endswith(".txt"):
                filepath = os.path.join(self.directory, filename)

                with open(filepath, "r", encoding=self.encoding) as f:
                    content = f.read()

                yield Document(
                    page_content=content,
                    metadata={
                        "source": filepath,
                        "filename": filename,
                        "size": len(content)
                    }
                )


# 사용
loader = CustomTextLoader("./my_documents")
documents = loader.load()  # lazy_load()의 결과를 리스트로 모은다
