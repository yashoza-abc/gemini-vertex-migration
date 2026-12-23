# Step-by-Step Checklist: Migrating from Gemini Developer API to Vertex AI

Follow these steps to migrate your Python application from the Gemini Developer API (`generativelanguage.googleapis.com`) to Vertex AI (`aiplatform.googleapis.com`).

---

## 0. Prerequisites
- **Python 3.10+** installed.
- **Google Cloud CLI (`gcloud`)** installed:
  - **Windows:** `winget install Google.CloudSDK`
  - **macOS:** `brew install --cask google-cloud-sdk`
  - **Linux / Other:** See the [official `gcloud` install docs](https://cloud.google.com/sdk/docs/install).
  - Initialize and sign in with `gcloud init`.

---

## 1. Google Cloud Project Setup
1. **Select or create a GCP project** (you can reuse the project already linked to your AI Studio API key, or create a new one).
2. **Enable billing** on that project in the Google Cloud Console.
3. **Enable the Vertex AI API:**
   ```bash
   gcloud services enable aiplatform.googleapis.com --project="YOUR_GCP_PROJECT_ID"
   ```

## 2. Authentication & Permissions (Replacing `GEMINI_API_KEY`)
4. **Grant IAM permission:** Assign the **Vertex AI User** role (`roles/aiplatform.user`) to your user account or production service account:
   ```bash
   # For a user account:
   gcloud projects add-iam-policy-binding YOUR_GCP_PROJECT_ID \
       --member="user:YOUR_EMAIL@example.com" \
       --role="roles/aiplatform.user"

   # For a service account:
   gcloud projects add-iam-policy-binding YOUR_GCP_PROJECT_ID \
       --member="serviceAccount:YOUR_SA_NAME@YOUR_GCP_PROJECT_ID.iam.gserviceaccount.com" \
       --role="roles/aiplatform.user"
   ```
5. **Authenticate locally (for development):**
   ```bash
   gcloud auth application-default login
   ```
   - *Production on GCP (Cloud Run, GKE, Compute Engine):* Attach the service account with `roles/aiplatform.user`—ADC picks it up automatically.
   - *External / non-GCP servers:* Download a service account JSON key and set `GOOGLE_APPLICATION_CREDENTIALS` to its path.
6. **Remove `GEMINI_API_KEY`** from your environment/secrets so your app does not accidentally fall back to the Developer API.

## 3. Code & Dependency Updates
7. **Ensure you are using the unified SDK:**
   ```bash
   pip install google-genai
   ```
   *(If you were using the older `google-generativeai` package, switch imports to `from google import genai`.)*
8. **Update `genai.Client(...)`** as shown in [migration_guide.py](migration_guide.py):
   ```python
   client = genai.Client(
       vertexai=True,
       project="YOUR_GCP_PROJECT_ID",
       location="global",  # or a region like "us-central1"
   )
   ```
   *(Alternatively, keep `genai.Client()` and set `GOOGLE_GENAI_USE_VERTEXAI=true`, `GOOGLE_CLOUD_PROJECT`, and `GOOGLE_CLOUD_LOCATION`.)*
9. **Update file uploads (if applicable):** If your app uses `client.files.upload(...)`, move those files to a Google Cloud Storage (GCS) bucket and pass `gs://bucket/file` URIs via `types.Part.from_uri(...)`.
10. **Re-run fine-tuning (if applicable):** Any models tuned in AI Studio must be re-trained in Vertex AI using training data stored in GCS.

## 4. Test & Run the Files
11. **Install dependencies:**
    ```powershell
    pip install -r requirements.txt
    ```
12. **Run the Gemini Developer API example** ([01_gemini_developer_api.py](01_gemini_developer_api.py)):
    Make sure `GEMINI_API_KEY` is set in your `.env` file (copy [.env.example](.env.example) to `.env` if not yet added), then run:
    ```powershell
    python 01_gemini_developer_api.py
    ```
13. **Run the Vertex AI example** ([02_vertex_ai.py](02_vertex_ai.py)):
    Make sure `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (e.g., `global` or `asia-south1`) are set in your `.env` file (copy [.env.example](.env.example) to `.env` if not yet added), then run:
    ```powershell
    python 02_vertex_ai.py
    ```
