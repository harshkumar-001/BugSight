
import streamlit as st
import difflib
from urllib.parse import urlparse

from repo_fetcher import fetch_github_repo
from gemini_debugger import analyze_bug

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="BugSight | AI Debugger",
    page_icon="🐞",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #e5e7eb;
}
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #151f38, #101827);
    padding: 28px;
    border: 1px solid #263653;
    border-radius: 16px;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 42px;
    margin-bottom: 5px;
    color: #ffffff;
}
.hero p {
    color: #aab8d0;
    font-size: 16px;
}
.section {
    background: #121b2e;
    border: 1px solid #263653;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 18px;
}
div.stButton > button {
    background: #4f7cff;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    width: 100%;
}
div.stButton > button:hover {
    background: #315fe0;
    color: white;
}
[data-testid="stMetric"] {
    background: #121b2e;
    border: 1px solid #263653;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>🐞 BugSight</h1>
    <p>Video-to-Patch AI Debugger</p>
    <p>Turn bug recordings into understandable code fixes.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT SECTION ----------------
st.markdown("## 🔍 Start a new analysis")
st.write("Connect your GitHub repository and upload a screen recording.")

with st.form("bug_analysis_form"):
    repo_url = st.text_input(
        "GitHub Repository URL",
        placeholder="https://github.com/username/repository"
    )

    video = st.file_uploader(
        "Upload bug recording",
        type=["mp4"],
        help="Upload an MP4 screen recording showing the bug."
    )

    submitted = st.form_submit_button(
        "🚀 Analyze Bug",
        type="primary"
    )

# ---------------- VIDEO PREVIEW ----------------
if video is not None:
    st.markdown("### 🎬 Recording preview")
    st.video(video)

    size_mb = video.size / (1024 * 1024)
    st.caption(f"File size: {size_mb:.2f} MB")

# ---------------- ANALYSIS ----------------
if submitted:

    parsed_url = urlparse(repo_url.strip())

    valid_url = (
        parsed_url.scheme in ["http", "https"]
        and parsed_url.netloc.lower() == "github.com"
        and len(parsed_url.path.strip("/").split("/")) >= 2
    )

    if not valid_url:
        st.error("Enter a valid GitHub repository URL.")

    elif video is None:
        st.error("Please upload an MP4 recording.")

    else:
        try:
            progress = st.progress(0)
            status = st.empty()

            status.info("Step 1/3 — Fetching GitHub repository...")
            repository_code = fetch_github_repo(repo_url.strip())
            progress.progress(30)

            if not repository_code.strip():
                st.error("No supported source code was found.")
                st.stop()

            status.info("Step 2/3 — Preparing video...")
            with open("uploaded_bug.mp4", "wb") as f:
                f.write(video.getbuffer())
            progress.progress(50)

            status.info("Step 3/3 — Analyzing bug with Gemini...")
            result = analyze_bug("uploaded_bug.mp4", repository_code)
            progress.progress(100)

            st.session_state["result"] = result
            st.session_state["repository_code"] = repository_code

            status.success("Analysis completed successfully!")
            st.balloons()

        except Exception as e:
            st.error(f"Analysis failed: {e}")

# ---------------- RESULTS ----------------
if "result" in st.session_state:

    result = st.session_state["result"]

    st.divider()
    st.markdown("## 📊 Bug Analysis Report")
    st.caption("AI-generated debugging results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Offending file",
            result.get("offending_file") or "Unknown"
        )

    with col2:
        st.metric(
            "Problem line",
            result.get("line_number") or "Not identified"
        )

    tab1, tab2, tab3 = st.tabs([
        "🔎 Root Cause & Flowchart",
        "📝 Code Diff",
        "💻 Raw Patch"
    ])

    # ROOT CAUSE
    with tab1:
        st.markdown("### Root Cause")
        st.info(result.get("root_cause", "Not available"))

        st.markdown("### Execution Flowchart")
        diagram = result.get("mermaid_diagram", "")

        if diagram:
            st.code(diagram, language="mermaid")
        else:
            st.warning("No flowchart was generated.")

    # CODE DIFF
    with tab2:
        st.markdown("### Original vs Fixed Code")

        file_name = result.get("offending_file", "")
        source = st.session_state["repository_code"]
        old_code = ""

        if file_name:
            marker = f"FILE: {file_name}"

            if marker in source:
                old_code = source.split(marker, 1)[1].split(
                    "\n\nFILE: ", 1
                )[0].strip()

        new_code = result.get("fixed_code", "")

        if old_code and new_code:
            diff = difflib.unified_diff(
                old_code.splitlines(),
                new_code.splitlines(),
                fromfile="Original",
                tofile="Fixed",
                lineterm=""
            )
            st.code("\n".join(diff), language="diff")
        else:
            st.warning("Unable to generate a code comparison.")

    # RAW PATCH
    with tab3:
        st.markdown("### Complete Fixed Code")

        fixed_code = result.get("fixed_code", "")

        st.code(fixed_code, language="python")

        st.download_button(
            label="⬇️ Download Fixed Code",
            data=fixed_code,
            file_name="fixed_code.txt",
            mime="text/plain"
        )

# ---------------- FOOTER ----------------
st.divider()
st.caption("🐞 BugSight | AI-powered debugging assistant")
