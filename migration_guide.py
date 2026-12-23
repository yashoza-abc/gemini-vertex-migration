"""
Simple Migration Example: Gemini Developer API -> Vertex AI
Install: pip install google-genai
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

# ------------------------------------------------------------
# 1. BEFORE: Gemini Developer API (generativelanguage.googleapis.com)
#    Requires: export GEMINI_API_KEY="your-api-key"
# ------------------------------------------------------------
# client = genai.Client()

# ------------------------------------------------------------
# 2. AFTER: Vertex AI (aiplatform.googleapis.com)
#    Requires:
#      gcloud services enable aiplatform.googleapis.com --project="YOUR_PROJECT_ID"
#      gcloud auth application-default login
# ------------------------------------------------------------
client = genai.Client(
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT", "YOUR_GCP_PROJECT_ID"),
    location=os.getenv("GOOGLE_CLOUD_LOCATION", "global"),
)

# ------------------------------------------------------------
# 3. Your generation code stays exactly the same!
# ------------------------------------------------------------
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain cloud migration in one sentence.",
)
print(response.text)
