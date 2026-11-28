from typing import List, Union
import numpy as np
from PIL import Image
from sentence_transformers import SentenceTransformer


class MultimodalEmbeddings:
    """멀티모달 임베딩 (CLIP 기반)"""

    def __init__(self):
        # 이미지는 CLIP 원본, 텍스트는 같은 512차원 공간에 맞춘 다국어 인코더
        self.image_model = SentenceTransformer("clip-ViT-B-32")
        self.text_model = SentenceTransformer("sentence-transformers/clip-ViT-B-32-multilingual-v1")

    def embed_text(self, text: str) -> List[float]:
        """텍스트 임베딩"""
        return self.text_model.encode(text).tolist()

    def embed_image(self, image_path: str) -> List[float]:
        """이미지 임베딩"""
        return self.image_model.encode(Image.open(image_path)).tolist()

    def embed_documents(self, items: List[dict]) -> List[List[float]]:
        """문서/이미지 임베딩"""
        embeddings = []

        for item in items:
            if item.get("type") == "image":
                emb = self.embed_image(item["path"])
            else:
                emb = self.embed_text(item["text"])
            embeddings.append(emb)

        return embeddings

    def similarity(self, query_emb: List[float], doc_emb: List[float]) -> float:
        """코사인 유사도"""
        q = np.array(query_emb)
        d = np.array(doc_emb)

        return float(np.dot(q, d) / (np.linalg.norm(q) * np.linalg.norm(d)))
