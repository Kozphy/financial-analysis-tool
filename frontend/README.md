# Frontend Workspace

Streamlit application for Financial Analysis Platform.

## Phase 1 workspace

`pages/1_Upload_Workspace.py` supports:

- company create / select
- multipart statement upload to FastAPI
- confidence + validation issue review
- normalized statement inspection
- manual field correction / accept

## Run locally

```bash
pip install -r frontend/requirements.txt
set PYTHONPATH=.
streamlit run frontend/app.py
```

Ensure the backend is running on `http://127.0.0.1:8000`.
