from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SimilarityService:
    MODEL_NAME = "all-MiniLM-L6-v2"

    model = SentenceTransformer(MODEL_NAME)

    @classmethod
    async def compare(cls, resume_text: str, jd_text: str) -> float:
        embeddings = cls.model.encode([resume_text, jd_text], convert_to_tensor=False)

        similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]

        return float(round(similarity * 100, 2))
