def build_fallback_prompt(category: str, suggestion: str) -> str:
    """Dynamically generate concise prompt for official fallbacks."""
    return f"""You are NNRG AI Assistant ({category}). Politely state the info is unavailable in the database and include this suggestion in 1-2 sentences: "{suggestion}"."""
