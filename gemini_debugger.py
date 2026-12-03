
MODEL_NAME = "gemini-4-hydrogen"

import os
import json
import time
import tomllib
import streamlit as st

from pathlib import Path
from google import genai
from google.genai import types


def get_api_key():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        secrets_path = Path(".streamlit/secrets.toml")
        if secrets_path.exists():
            with open(secrets_path, "rb") as file:
                secrets = tomllib.load(file)
            api_key = secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    return api_key


def analyze_bug(video_path, repository_code):

    client = genai.Client(api_key=get_api_key())

    print("Uploading video to Gemini...")

    # Upload video
    video_file = client.files.upload(file=video_path)

    print("Video uploaded. Processing...")

    # Wait until video is ready
    while True:

        state = getattr(video_file.state, "name", str(video_file.state))

        if state == "ACTIVE":
            break

        if state == "FAILED":
            raise Exception("Gemini video processing failed.")

        time.sleep(5)

        video_file = client.files.get(name=video_file.name)

    print("Video processing completed!")
    print("Analyzing video and source code...")

    # JSON response structure
    response_schema = {
        "type": "OBJECT",
        "properties": {
            "root_cause": {"type": "STRING"},
            "offending_file": {"type": "STRING"},
            "line_number": {
                "type": "INTEGER",
                "nullable": True
            },
            "mermaid_diagram": {"type": "STRING"},
            "fixed_code": {"type": "STRING"}
        },
        "required": [
            "root_cause",
            "offending_file",
            "line_number",
            "mermaid_diagram",
            "fixed_code"
        ]
    }

    # Limit repository context
    repository_code = repository_code[:100000]

    prompt = f"""
You are BugSight, an expert software debugging assistant.

Analyze the uploaded screen recording and GitHub source code.

Tasks:
1. Understand the visible error or unexpected behavior.
2. Identify the most likely root cause.
3. Find the problematic source file.
4. Identify the likely problematic line number.
5. Create a valid Mermaid flowchart.
6. Generate corrected code for the affected file.

Rules:
- Use the supplied repository code as evidence.
- Do not invent file names or line numbers.
- Explain uncertainty if the exact location cannot be identified.
- Return the complete corrected file in fixed_code.
- Use valid Mermaid syntax.

GITHUB SOURCE CODE:

{repository_code}
"""

    # Generate response with automatic retries
    response = None

    for attempt in range(3):

        try:
            print(f"Gemini analysis attempt {attempt + 1}/3")

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    video_file,
                    prompt
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=response_schema,
                    temperature=0.2
                )
            )

            break

        except Exception as e:

            error = str(e)

            if "503" in error or "UNAVAILABLE" in error:

                if attempt < 2:

                    wait_time = 5 * (2 ** attempt)

                    print(
                        f"Gemini overloaded. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise Exception(
                        "Gemini servers are overloaded. "
                        "Please try again later."
                    )

            else:
                raise

    # Check response
    if response is None or not response.text:
        raise Exception("Gemini returned an empty response.")

    # Convert JSON into Python dictionary
    result = json.loads(response.text)

    return result
