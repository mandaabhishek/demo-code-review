def review_code_with_llm(filename, code_patch):
    """
    Simulates AI code review.
    Later this will connect to real LLM.
    """

    comments = []

    if "== None" in code_patch:
        comments.append({
            "file": filename,
            "type": "Bug",
            "message": "Use `is None` instead of `== None`"
        })

    if "password" in code_patch:
        comments.append({
            "file": filename,
            "type": "Security",
            "message": "Hardcoded credentials detected"
        })

    if "print(" in code_patch:
        comments.append({
            "file": filename,
            "type": "Style",
            "message": "Avoid using print statements in production code"
        })

    return comments
