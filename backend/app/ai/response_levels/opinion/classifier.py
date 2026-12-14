import re
from typing import Tuple, Optional

class OpinionClassifier:
    """
    Classifies whether a question is asking for subjective advice, 
    recommendations, comparisons, or decision-making.
    """
    CATEGORIES = {
        "Comparison": {"vs", "versus", "or", "better", "difference between", "compare", "from others", "than others", "different"},
        "Recommendation": {"recommend", "suggest", "best", "top", "good", "which one", "which", "perfect", "special", "why choose", "why join"},
        "Advice / Decision": {"should i", "how should i", "give me advice", "advice on", "what should i", "career advice", "how is", "why"},
        "Pros & Cons": {"pros and cons", "advantages", "disadvantages", "benefits", "drawbacks"},
        "Campus & Academics": {"happy", "satisfied", "review", "opinion", "academics", "acdmics", "clg", "college", "students", "campus", "environment", "teaching", "quality", "others"}
    }

    @classmethod
    def classify(cls, question: str) -> Tuple[bool, Optional[str]]:
        # Clean text
        clean_q = re.sub(r'[^\w\s]', '', question.lower())
        words = set(clean_q.split())
        
        for category, phrases in cls.CATEGORIES.items():
            for phrase in phrases:
                if phrase in clean_q:
                    if len(phrase.split()) == 1:
                        if phrase in words:
                            return True, category
                    else:
                        return True, category

        # Fallback for any natural conversational question starting with question words
        if any(clean_q.startswith(w) for w in ["how", "why", "does", "is", "are", "what", "can", "should"]):
            return True, "Advice / Decision"
                        
        return False, None
