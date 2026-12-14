from sentence_transformers import SentenceTransformer

from app.core.config import settings
from app.rag.chunker import TextChunk


_embedding_model: SentenceTransformer | None = None


def get_embedding_model() -> SentenceTransformer:
    global _embedding_model
    if _embedding_model is None:
        try:
            _embedding_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        except Exception as e:
            print(f"⚠️ Network check failed when loading '{settings.EMBEDDING_MODEL}' ({e}). Falling back to local cache...")
            try:
                _embedding_model = SentenceTransformer(settings.EMBEDDING_MODEL, local_files_only=True)
            except Exception as inner_e:
                raise RuntimeError(
                    f"Failed to load embedding model '{settings.EMBEDDING_MODEL}' locally and online."
                ) from inner_e
        print("⚡ Embedding model initialized successfully")
    return _embedding_model


class EmbeddingService:
    @property
    def model(self) -> SentenceTransformer:
        return get_embedding_model()

    def embed(self, text: str) -> list[float]:
        embedding = self.model.encode(
            text,
            normalize_embeddings=True,
            convert_to_numpy=True,
        )
        return embedding.tolist()

    def embed_chunks(
        self,
        chunks: list[TextChunk],
    ) -> list[dict]:

        documents: list[dict] = []

        embeddings = self.model.encode(
            [chunk.content for chunk in chunks],
            normalize_embeddings=True,
            convert_to_numpy=True,
        )

        for chunk, embedding in zip(chunks, embeddings):
            raw_metadata = {
                "document_id": chunk.document_id,
                "url": chunk.url,
                "title": chunk.title,
                **chunk.metadata,
            }

            clean_metadata = {}

            for k, v in raw_metadata.items():
                if v is None:
                    continue
                if isinstance(v, (str, int, float, bool)):
                    clean_metadata[k] = v
                else:
                    clean_metadata[k] = str(v)

            documents.append(
                {
                    "id": str(chunk.id),
                    "text": chunk.content,
                    "embedding": embedding.tolist(),
                    "metadata": clean_metadata,
                }
            )

        return documents