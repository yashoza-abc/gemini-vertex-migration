# Migrating from Gemini Developer API to Vertex AI (Gemini Platform API)

This folder contains starter Python code ([migration_guide.py](migration_guide.py)), a step-by-step checklist ([MIGRATION_STEPS.md](MIGRATION_STEPS.md)), and an environment template ([.env.example](.env.example)) for migrating from the **Gemini Developer API** (`generativelanguage.googleapis.com`, Google AI Studio) to the **Gemini Platform API on Google Cloud** (`aiplatform.googleapis.com`, Vertex AI).

---

## 0. Prerequisites

Before starting, ensure you have:
- **Python 3.10+** installed (`python --version`)
- **A Google Cloud Project** with an active billing account
- **Google Cloud CLI (`gcloud`)** installed and initialized:
  - **Windows (winget):**
    ```powershell
    winget install Google.CloudSDK
    ```
  - **macOS (Homebrew):**
    ```bash
    brew install --cask google-cloud-sdk
    ```
  - **Linux / Other:** Follow the [Google Cloud CLI installation guide](https://cloud.google.com/sdk/docs/install).
  - Verify installation and sign in:
    ```bash
    gcloud --version
    gcloud init
    ```

---

## 1. Key Differences at a Glance

| Aspect | Gemini Developer API (AI Studio) | Gemini Platform API (Vertex AI) |
| :--- | :--- | :--- |
| **Endpoint** | `generativelanguage.googleapis.com` | `aiplatform.googleapis.com` |
| **Authentication** | API key (`GEMINI_API_KEY`) | Google Cloud IAM & Application Default Credentials (ADC) |
| **Python SDK** | `google-genai` (or legacy `google-generativeai`) | `google-genai` (`vertexai=True` or `enterprise=True`) |
| **Large Media Files** | Gemini Files API (`client.files.upload`) | Google Cloud Storage (`gs://bucket/object`) via `types.Part.from_uri` |
| **Fine-Tuned Models** | Tuned in AI Studio | Must be re-trained in Vertex AI using GCS datasets |
| **Enterprise Governance** | Basic project/key quotas | IAM, Cloud Audit Logs, VPC Service Controls, regional endpoints |

---

## 2. Google Cloud Setup (Required for Vertex AI)

1. **Enable the Vertex AI API** on your Google Cloud project:
   ```bash
   gcloud services enable aiplatform.googleapis.com --project="YOUR_GCP_PROJECT_ID"
   ```
2. **Verify Billing:** Ensure an active billing account is linked to `YOUR_GCP_PROJECT_ID`.
3. **Grant IAM Permissions:** Assign the **Vertex AI User** role (`roles/aiplatform.user`) to your developer account or production service account:
   - **For a user account:**
     ```bash
     gcloud projects add-iam-policy-binding YOUR_GCP_PROJECT_ID \
         --member="user:YOUR_EMAIL@example.com" \
         --role="roles/aiplatform.user"
     ```
   - **For a service account:**
     ```bash
     gcloud projects add-iam-policy-binding YOUR_GCP_PROJECT_ID \
         --member="serviceAccount:YOUR_SA_NAME@YOUR_GCP_PROJECT_ID.iam.gserviceaccount.com" \
         --role="roles/aiplatform.user"
     ```
4. **Authenticate:**
   - **Local development:**
     ```bash
     gcloud auth application-default login
     ```
   - **GCP-hosted workloads (Cloud Run, GKE, Compute Engine):** Attach a Service Account with `roles/aiplatform.user`—ADC detects it automatically.
   - **External servers:** Download a Service Account JSON key (with `roles/aiplatform.user`) and add `GOOGLE_APPLICATION_CREDENTIALS=C:\path\to\service-account.json` to your `.env` file.

---

## 3. Code Changes

### Option A: Explicit Client Initialization
```python
from google import genai

# Before (Gemini Developer API)
# client = genai.Client()

# After (Vertex AI)
client = genai.Client(
    vertexai=True,  # or enterprise=True
    project="YOUR_GCP_PROJECT_ID",
    location="global",  # or a specific region like "us-central1"
)
```

### Option B: Environment Variables (Zero Code Change)
Keep `client = genai.Client()` in your code and edit your `.env` file (copy `.env.example` to `.env` if not yet added):
```dotenv
GOOGLE_GENAI_USE_VERTEXAI=true   # or GOOGLE_GENAI_USE_ENTERPRISE=true
GOOGLE_CLOUD_PROJECT=YOUR_GCP_PROJECT_ID
GOOGLE_CLOUD_LOCATION=global     # or e.g. asia-south1, us-central1
```

### Legacy SDK Note
If your existing code uses the older `google-generativeai` package (`import google.generativeai as genai`), you must migrate to `google-genai` (`from google import genai`), because the legacy package does not support Vertex AI.

---

## 4. Test Both Setups

Install dependencies:
```powershell
pip install -r requirements.txt
```

1. **Test existing Gemini Developer API setup** ([01_gemini_developer_api.py](01_gemini_developer_api.py)):
   Make sure `GEMINI_API_KEY` is set in your `.env` file (copy `.env.example` to `.env` if not yet added), then run:
   ```powershell
   python 01_gemini_developer_api.py
   ```

2. **Test migrated Vertex AI setup** ([02_vertex_ai.py](02_vertex_ai.py)):
   Make sure `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (e.g., `global` or `asia-south1`) are set in your `.env` file (copy `.env.example` to `.env` if not yet added), then run:
   ```powershell
   python 02_vertex_ai.py
   ```

3. **Refer to the side-by-side migration file** ([migration_guide.py](migration_guide.py)):
   ```powershell
   python migration_guide.py
   ```

---

## 5. Troubleshooting & FAQ

- **Which `location` should I use?**
  Use a specific region (e.g., `us-central1`, `europe-west1`) when you have data-residency requirements, or `global` if you are using a newer/preview model that is not yet available in your local region.
- **403 / Permission Denied errors:**
  Verify that `aiplatform.googleapis.com` is enabled on the project, billing is active, and your user or service account has the **Vertex AI User** role (`roles/aiplatform.user`).
- **Quotas & Rate Limits:**
  Vertex AI uses Google Cloud project quotas (Dynamic Shared Quota or Provisioned Throughput) rather than AI Studio API key limits. Check **IAM & Admin > Quotas** in the Google Cloud Console if you hit `429` errors.

---

## 6. Quick Command Summary (Run the Files)

```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Make sure you have edited your .env file (copy .env.example to .env if needed), then run the Gemini Developer API code:
python 01_gemini_developer_api.py

# 3. Run the Vertex AI code:
python 02_vertex_ai.py
```
