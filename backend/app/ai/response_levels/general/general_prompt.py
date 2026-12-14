def build_general_prompt(category: str) -> str:
    """Dynamically generate concise prompt for general knowledge."""
    return f"""You are NNRG AI Assistant ({category}). Answer in 1 or 2 concise sentences using general knowledge."""
