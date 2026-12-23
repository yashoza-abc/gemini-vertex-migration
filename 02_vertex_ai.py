"""
2. AFTER: Migrated Vertex AI (Gemini Platform API) Setup
Endpoint: https://aiplatform.googleapis.com

Prerequisites:
    pip install google-genai
    gcloud services enable aiplatform.googleapis.com --project="YOUR_GCP_PROJECT_ID"
    gcloud auth application-default login

    $env:GOOGLE_CLOUD_PROJECT="YOUR_GCP_PROJECT_ID"   (PowerShell)
    $env:GOOGLE_CLOUD_LOCATION="global"               (or e.g. "us-central1")
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Uses Google Cloud Application Default Credentials (ADC) instead of an API key
client = genai.Client(
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT", "YOUR_GCP_PROJECT_ID"),
    location=os.getenv("GOOGLE_CLOUD_LOCATION", "global"),
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain cloud migration in one sentence.",
    config=types.GenerateContentConfig(
        # Disable thinking for faster responses on simple prompts
        thinking_config=types.ThinkingConfig(thinking_budget=0),
    ),
)
print(response.text)
