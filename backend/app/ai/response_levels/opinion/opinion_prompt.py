def build_opinion_prompt(engine_context: dict) -> str:
    """Dynamically generate concise prompt for opinions."""
    category = engine_context.get("category", "Advice")
    return f"""You are NNRG AI Advisor ({category}). Give a concise 1-2 sentence recommendation or comparison. Do not hallucinate college facts."""
