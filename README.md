# Predictive Tab Manager (ML Context Classifier)

This repository contains a simple prototype: a Chrome extension frontend and a Python FastAPI backend that classifies the current active tab context (Work-Related, Research/Neutral, Distracting).

## Structure

- backend/
  - requirements.txt  - Python dependencies
  - app.py            - FastAPI app with a mock classifier

- frontend/
  - package.json      - frontend dependencies and scripts (Vite + React)
  - index.html        - entry HTML
  - src/
    - main.jsx
    - App.jsx         - React UI that calls the backend
    - styles.css
  - manifest.json     - Chrome extension manifest (MV3)

## Quick start - Backend

1. Open a terminal in `backend/`:

```powershell
cd c:\Project_help\Chrome_Extensions\predictive-tab-manager\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run the FastAPI server:

```powershell
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

3. Health check (open in browser):

http://127.0.0.1:8000/health

## Quick start - Frontend (development)

1. In a new terminal, open `frontend/` and install packages:

```powershell
cd c:\Project_help\Chrome_Extensions\predictive-tab-manager\frontend
npm install
npm run dev
```

2. Development notes:
- While `vite` dev server is running you can preview the UI at http://localhost:5173 — however the Chrome extension popup must be a built static folder for loading as an unpacked extension. The React code uses the `chrome.tabs` API which is only available when loaded as a Chrome extension.

## Build and load as an unpacked extension

1. Build the frontend production bundle:

```powershell
cd c:\Project_help\Chrome_Extensions\predictive-tab-manager\frontend
npm run build
```

2. After building, the `dist/` folder will contain `index.html` and assets. Open Chrome and go to `chrome://extensions` -> Enable Developer mode -> "Load unpacked" -> select `...\predictive-tab-manager\frontend\dist`.

3. Make sure the backend is running (uvicorn). Click the extension icon, then click "Classify Current Context" to send the active tab URL/title to the backend and see the prediction.

## Notes, next steps and improvements

- Replace the `mock_ml_classify` heuristics with a real ML model (scikit-learn / transformers). Save a trained model in `backend/` and load it in `app.py`.
- Improve privacy: do classification locally in the extension (no network) or use a workspace-limited local model server. Consider hashing or tokenizing URLs.
- Add telemetry opt-in, rate limiting, and caching of recent predictions.
- Add unit tests for backend endpoints and a small integration test that runs the server and exercises `/classify`.

## Troubleshooting

- If the backend packages are missing, install them with pip as shown above.
- If `chrome.tabs.query` returns no data during development, load the built extension into Chrome (dev server won't provide the chrome API).

---

If you want, I can:
- Add a simple pytest test for the backend `/classify` endpoint.
- Wire up a small scikit-learn example model (train on synthetic data) and demonstrate saving/loading it.
- Provide a tiny PowerShell script to automate build + load packaging steps.
