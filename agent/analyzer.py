from agent.llm_reviewer import review_code_with_llm


def analyze_files(changed_files):
    """
    Coordinates analysis of all changed files
    """
    all_comments = []

    for file in changed_files:
        filename = file["filename"]
        patch = file["patch"]

        if not patch:
            continue

        comments = review_code_with_llm(filename, patch)
        all_comments.extend(comments)

    return all_comments
