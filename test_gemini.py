
from repo_fetcher import fetch_github_repo
from gemini_debugger import analyze_bug


# Enter your GitHub repository URL
repo_url = input("Enter GitHub repository URL: ")

# Enter your MP4 video path
video_path = input("Enter video file path: ").strip().strip('"')


try:
    print("\nFetching GitHub source code...")

    repository_code = fetch_github_repo(repo_url)

    if not repository_code.strip():
        raise Exception("No supported source code files found.")

    print("Repository fetched successfully!")

    result = analyze_bug(video_path, repository_code)

    print("\n========== BUGSIGHT RESULTS ==========")

    print("\nROOT CAUSE:")
    print(result["root_cause"])

    print("\nOFFENDING FILE:")
    print(result["offending_file"])

    print("\nLINE NUMBER:")
    print(result["line_number"])

    print("\nMERMAID DIAGRAM:")
    print(result["mermaid_diagram"])

    print("\nFIXED CODE:")
    print(result["fixed_code"])

except Exception as error:
    print("\nERROR:", error)
