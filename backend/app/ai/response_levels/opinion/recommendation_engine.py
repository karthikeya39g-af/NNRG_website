from typing import Any

class RecommendationEngine:
    """
    Evaluates context, history, and intent to prepare structured data 
    for the opinion prompt.
    """
    @staticmethod
    def prepare_context(question: str, history: list[dict], category: str) -> dict[str, Any]:
        # Extract previous assistant recommendations to avoid repeating
        previous_recommendations = []
        for msg in history:
            if msg["role"] == "assistant":
                # Very basic extraction of previous points
                previous_recommendations.append(msg["content"][:100] + "...")

        return {
            "question": question,
            "category": category,
            "history_summary": previous_recommendations
        }
