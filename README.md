# Migrating from Gemini Developer API to Vertex AI (Gemini Platform API)

This folder contains starter Python code ([migration_guide.py](migration_guide.py)), a step-by-step checklist ([MIGRATION_STEPS.md](MIGRATION_STEPS.md)), and an environment template ([.env.example](.env.example)) for migrating from the **Gemini Developer API** (`generativelanguage.googleapis.com`, Google AI Studio) to the **Gemini Platform API on Google Cloud** (`aiplatform.googleapis.com`, Vertex AI).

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
3. **Grant IAM Permissions:** Assign the **Vertex AI User** role (`roles/aiplatform.user`) to your developer account or production service account.
4. **Authenticate:**
   - **Local development:**
     ```bash
     gcloud auth application-default login
     ```
   - **GCP-hosted workloads (Cloud Run, GKE, Compute Engine):** Attach a Service Account with `roles/aiplatform.user`—ADC detects it automatically.
   - **External servers:** Download a Service Account JSON key (with `roles/aiplatform.user`) and set:
     ```powershell
     $env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\service-account.json"
     ```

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
Keep `client = genai.Client()` in your code and set:
```powershell
$env:GOOGLE_GENAI_USE_VERTEXAI="true"   # or GOOGLE_GENAI_USE_ENTERPRISE="true"
$env:GOOGLE_CLOUD_PROJECT="YOUR_GCP_PROJECT_ID"
$env:GOOGLE_CLOUD_LOCATION="global"     # or "us-central1"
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
   ```powershell
   $env:GEMINI_API_KEY="your-api-key"
   python 01_gemini_developer_api.py
   ```

2. **Test migrated Vertex AI setup** ([02_vertex_ai.py](02_vertex_ai.py)):
   ```powershell
   $env:GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
   $env:GOOGLE_CLOUD_LOCATION="global"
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
