import requests
import os

GITHUB_API_URL = "https://api.github.com"


def get_pr_files(owner, repo, pr_number, token):
    """
    Fetches changed files from a GitHub Pull Request
    """
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/pulls/{pr_number}/files"

    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception("Failed to fetch PR files")

    files = response.json()

    changed_files = []
    for file in files:
        changed_files.append({
            "filename": file["filename"],
            "patch": file.get("patch", "")
        })

    return changed_files
