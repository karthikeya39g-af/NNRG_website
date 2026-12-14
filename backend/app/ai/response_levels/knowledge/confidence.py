from .models import ContextResult

class ConfidenceCalculator:
    def __init__(self, target_chunks: int = 3):
        self.target_chunks = target_chunks

    def calculate(self, documents: list[dict], context: ContextResult) -> float:
        if not documents or not context.text.strip():
            return 0.0

        # ponytail: factor Chroma vector distance into confidence score to prevent hallucinations on weak matches
        top_dist = documents[0].get("score", 1.0)
        
        # If top distance is high (> 0.85), relevance is low -> reduce base confidence
        if top_dist > 0.85:
            base_score = max(0.1, 0.9 - top_dist)
        else:
            base_score = 0.70

        chunk_ratio = min(len(documents) / max(self.target_chunks, 1), 1.0)
        score = base_score + (chunk_ratio * 0.20) + (0.10 if context.is_complete else 0.05)

        return max(0.0, min(round(score, 2), 1.0))

