"""
1. BEFORE: Existing Gemini Developer API Setup
Endpoint: https://generativelanguage.googleapis.com

Prerequisites:
    pip install google-genai
    $env:GEMINI_API_KEY="your-aistudio-api-key"   (PowerShell)
    export GEMINI_API_KEY="your-aistudio-api-key" (Bash)
"""

from google import genai

# Automatically reads GEMINI_API_KEY from the environment
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain cloud migration in one sentence.",
)
print(response.text)
