import re
import hashlib

def clean_text(text: str) -> str:
    """Fast text cleaning for deduplication hashing."""
    # Remove all non-alphanumeric chars and lowercase
    text = re.sub(r'[^\w\s]', '', text.lower())
    return ' '.join(text.split())

def hash_text(text: str) -> str:
    """Create a fast hash for text chunks."""
    return hashlib.md5(text.encode('utf-8')).hexdigest()
