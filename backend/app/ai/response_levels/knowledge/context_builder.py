from .models import ContextResult
from .utils import clean_text, hash_text

class ContextBuilder:
    def __init__(self, max_tokens: int = 180):
        self.max_tokens = max_tokens

    def build(self, documents: list[dict]) -> ContextResult:
        if not documents:
            return ContextResult(text="", chunk_count=0, is_complete=False)

        seen_hashes = set()
        final_paragraphs = []
        token_count = 0
        chunk_count = 0
        is_complete = True

        for doc in documents:
            text = doc.get("text", "")
            if not text:
                continue
            
            # Simple split by paragraphs/newlines to maintain structure but allow granular deduplication
            paragraphs = text.split('\n')
            
            for para in paragraphs:
                para = para.strip()
                if not para:
                    continue

                cleaned = clean_text(para)
                if not cleaned:
                    continue
                
                # Check for duplicate
                p_hash = hash_text(cleaned)
                if p_hash in seen_hashes:
                    continue
                
                seen_hashes.add(p_hash)
                
                # Fast approximation of tokens (words * 1.3)
                words = len(para.split())
                approx_tokens = int(words * 1.3)

                if token_count + approx_tokens > self.max_tokens:
                    is_complete = False
                    break
                
                final_paragraphs.append(para)
                token_count += approx_tokens
            
            if not is_complete:
                break
                
            chunk_count += 1

        context_text = "\n\n".join(final_paragraphs)
        return ContextResult(
            text=context_text,
            chunk_count=chunk_count,
            is_complete=is_complete
        )
