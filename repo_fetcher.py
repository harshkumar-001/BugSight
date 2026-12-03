
import requests
import os
import streamlit as st


def fetch_github_repo(repo_url):

    # Extract owner and repository name
    parts = repo_url.rstrip("/").split("/")

    if len(parts) < 2:
        raise ValueError("Invalid GitHub URL")

    owner = parts[-2]
    repo = parts[-1].replace(".git", "")

    # Get GitHub token from environment or Streamlit Secrets
    token = os.getenv("GITHUB_TOKEN")

    if not token:
        try:
            token = st.secrets.get("GITHUB_TOKEN")
        except Exception:
            token = None

    # Prepare GitHub API headers
    headers = {
        "Accept": "application/vnd.github+json"
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    # Get repository information
    base_url = f"https://api.github.com/repos/{owner}/{repo}"

    response = requests.get(
        base_url,
        headers=headers,
        timeout=20
    )
    response.raise_for_status()

    branch = response.json()["default_branch"]

    # Get repository files
    tree_url = f"{base_url}/git/trees/{branch}?recursive=1"

    tree_response = requests.get(
        tree_url,
        headers=headers,
        timeout=30
    )
    tree_response.raise_for_status()

    tree_data = tree_response.json()

    if tree_data.get("truncated"):
        raise Exception("Repository is too large to fetch completely")

    files = tree_data.get("tree", [])

    # Allowed source code extensions
    allowed_extensions = (
        ".py", ".js", ".jsx", ".ts",
        ".tsx", ".html", ".css",
        ".cpp", ".h", ".java"
    )

    source_code = ""

    # Download source files
    for file in files:

        if file["type"] != "blob":
            continue

        path = file["path"]

        if not path.endswith(allowed_extensions):
            continue

        if file.get("size", 0) > 50000:
            continue

        raw_url = (
            f"https://raw.githubusercontent.com/"
            f"{owner}/{repo}/{branch}/{path}"
        )

        result = requests.get(
            raw_url,
            headers=headers,
            timeout=60
        )

        if result.status_code == 200:
            source_code += f"\n\nFILE: {path}\n"
            source_code += result.text

    if not source_code:
        raise Exception("No supported source code files found in repository")

    return source_code
