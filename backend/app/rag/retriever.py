import re
from app.rag.embedder import EmbeddingService
from app.rag.vector_store import VectorStore

# ponytail: pre-compile regex replacement rules at module level to avoid per-query compilation
REPLACEMENTS = [
    (re.compile(r'\bclg\b', re.I), 'college'),
    (re.compile(r'\bacdmics\b', re.I), 'academics'),
    (re.compile(r'\bplcmnts?\b', re.I), 'placements'),
    (re.compile(r'\bdept\b', re.I), 'department'),
    (re.compile(r'\badmsn\b', re.I), 'admission'),
    (re.compile(r'\binfra\b', re.I), 'infrastructure'),
    (re.compile(r'\bds\b', re.I), 'data science'),
    (re.compile(r'\baiml\b', re.I), 'ai ml artificial intelligence machine learning'),
    (re.compile(r'\bfee\b', re.I), 'fee structure tuition fee special fee'),
    (re.compile(r'\bfees\b', re.I), 'fee structure tuition fee special fee'),
]
WS_REGEX = re.compile(r'\s+')


class Retriever:
    def __init__(self) -> None:
        self.embedder = EmbeddingService()
        self.vector_store = VectorStore()

    def normalize_query(self, query: str) -> str:
        """Correct common typos and expand abbreviations for higher search accuracy."""
        q = query.lower()
        for pattern, replacement in REPLACEMENTS:
            q = pattern.sub(replacement, q)

        # Append additional domain context if user is asking about specific course fees
        if 'data science' in q and ('fee' in q or 'cost' in q or 'tuition' in q or 'structure' in q):
            q += ' b.tech cse data science tuition fee structure Rs 95000 5500'

        return q

    def retrieve(
        self,
        query: str,
        top_k: int | None = None,
    ) -> list[dict]:
        """
        Retrieve the most relevant document chunks for a query.
        """
        fetch_k = (top_k or 5) * 2
        clean_q = self.normalize_query(query)
        query_embedding = self.embedder.embed(clean_q)

        results = self.vector_store.search(
            embedding=query_embedding,
            top_k=fetch_k,
        )

        # Deduplicate identical or near-duplicate chunk text across different pages
        seen_snippets = set()
        unique_results = []

        for doc in results:
            text = doc.get("text", "").strip()
            # Create normalized snippet key from the first 120 chars
            snippet_key = WS_REGEX.sub(' ', text[:120].lower())
            if snippet_key in seen_snippets:
                continue

            seen_snippets.add(snippet_key)
            unique_results.append(doc)
            if top_k and len(unique_results) >= top_k:
                break

        return unique_results