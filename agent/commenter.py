def post_comments(comments):
    """
    Displays review comments.
    Later this will post comments to GitHub PR.
    """
    print("\n🤖 AI Code Review Results:\n")

    for comment in comments:
        print(f"📄 File: {comment['file']}")
        print(f"⚠️ Type: {comment['type']}")
        print(f"💬 Message: {comment['message']}")
        print("-" * 40)
