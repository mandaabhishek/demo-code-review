from agent.github_client import get_pr_files
from agent.analyzer import analyze_files
from agent.commenter import post_comments


def main():
    OWNER = "mandaabhishek"
    REPO = "demo-code-review"
    PR_NUMBER = 1
    GITHUB_TOKEN = "your_personal_access_token"

    # Step 1: Fetch PR files
    changed_files = get_pr_files(
        owner=OWNER,
        repo=REPO,
        pr_number=PR_NUMBER,
        token=GITHUB_TOKEN
    )

    # Step 2: Analyze code
    comments = analyze_files(changed_files)

    # Step 3: Display results
    post_comments(comments)


if __name__ == "__main__":
    main()
