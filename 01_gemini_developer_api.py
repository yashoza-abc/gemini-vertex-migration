"""
1. BEFORE: Existing Gemini Developer API Setup
Endpoint: https://generativelanguage.googleapis.com

Prerequisites:
    pip install google-genai
    $env:GEMINI_API_KEY="your-aistudio-api-key"   (PowerShell)
    export GEMINI_API_KEY="your-aistudio-api-key" (Bash)
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Reads GEMINI_API_KEY from .env / environment and targets the Developer API
client = genai.Client(
    vertexai=False,
    api_key=os.getenv("GEMINI_API_KEY"),
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain cloud migration in one sentence.",
    config=types.GenerateContentConfig(
        # Disable thinking for faster responses on simple prompts
        thinking_config=types.ThinkingConfig(thinking_budget=0),
    ),
)
print(response.text)
