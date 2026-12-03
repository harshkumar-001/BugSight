
from repo_fetcher import fetch_github_repo

url = "https://github.com/octocat/Hello-World"

try:
    code = fetch_github_repo(url)

    print("Repository fetched successfully!")
    print(code[:3000])

except Exception as e:
    print("Error:", e)
