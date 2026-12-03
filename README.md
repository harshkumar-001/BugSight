# 🐞 BugSight — Video-to-Patch AI Debugger

**Turn bug recordings into understandable code fixes using AI.**

BugSight is an AI-powered debugging assistant that analyzes screen recordings of software bugs alongside GitHub repository source code to identify potential root causes and generate code fixes.

## 🚀 Key Features

- 🎥 **Video-Based Bug Detection:** Upload MP4 screen recordings of software bugs.
- 🔗 **GitHub Integration:** Fetch source code directly from public GitHub repositories.
- 🧠 **AI-Powered Analysis:** Uses Google Gemini multimodal AI to analyze video and source code.
- 🔍 **Root Cause Detection:** Identifies the likely cause of software issues.
- 📊 **Execution Flowchart:** Generates Mermaid flowcharts explaining the bug execution path.
- 💻 **Code Fix Generation:** Produces corrected source code for the affected file.
- 📝 **Code Diff:** Compare original and suggested code.
- 📥 **Raw Patch:** View and download the generated corrected code.

## ⚙️ How It Works

1. User enters a GitHub repository URL.
2. User uploads a screen recording of the bug.
3. BugSight fetches the repository source code using the GitHub REST API.
4. Gemini analyzes the video and source code.
5. The system identifies the likely root cause and affected file.
6. BugSight generates a Mermaid flowchart and corrected code.
7. Results are displayed in an interactive dashboard.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[Upload Bug Video]
    B --> D[GitHub Repository URL]
    D --> E[GitHub REST API]
    E --> F[Source Code]
    C --> G[Google Gemini AI]
    F --> G
    G --> H[Root Cause Analysis]
    G --> I[Mermaid Flowchart]
    G --> J[Fixed Code]
    H --> K[Results Dashboard]
    I --> K
    J --> K
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| Google Gemini | Multimodal AI analysis |
| GitHub REST API | Repository source code retrieval |
| Requests | HTTP communication |
| Mermaid.js | Flowchart representation |

## 📂 Project Structure

```text
BugSight/
│
├── main.py
├── gemini_debugger.py
├── repo_fetcher.py
├── requirements.txt
├── README.md
├── .gitignore
├── test_fetcher.py
└── test_gemini.py
```

## 💻 Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/harshkumar-001/BugSight.git
cd BugSight
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure API keys**

Create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
GITHUB_TOKEN = "your_github_token"
```

Never upload API keys to GitHub.

**6. Run the application**

```bash
streamlit run main.py
```

## 🌐 Deployment

The application is deployed using Streamlit Community Cloud.

**GitHub Repository:**  
https://github.com/harshkumar-001/BugSight

## 🎯 Project Objective

Traditional debugging often requires developers to manually reproduce bugs, inspect source code, and trace execution paths.

BugSight aims to simplify this process by combining visual bug recordings, repository analysis, and generative AI into one debugging workflow.

## 🔮 Future Enhancements

- Automated GitHub pull request generation.
- Support for additional programming languages.
- Improved debugging accuracy and validation.
- Interactive code suggestions.
- Integration with development environments.
- Automated test case generation.

## 👨‍💻 Project

**BugSight — AI-Powered Video-to-Patch Debugger**

Built using Python, Streamlit, Google Gemini, and GitHub REST API.
