# StorySpinner 2.0

An AI-powered creative writing studio built with Python, Streamlit, SQLite and Google's Gemini API.

## Features
- Generate, continue and rewrite stories
- Character and world builders
- Plot outlines and twists
- Writing assistant for rewriting, grammar, dialogue and summaries
- SQLite story library with download and delete

## Setup
1. Install Python 3.11 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:
   - Windows PowerShell: `py -m venv .venv` then `.venv\\Scripts\\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Create `.streamlit/secrets.toml` and add:
   `GEMINI_API_KEY = "your-key"`
6. Run: `streamlit run app.py`

Get an API key from https://aistudio.google.com/app/apikey. Check the selected model's availability and current quotas in Google AI Studio. The default model in `gemini_service.py` is `gemini-3.8-flash`; change `DEFAULT_MODEL` if that model is unavailable to your account.

## Deploy
Push the project to GitHub, then create an app at https://share.streamlit.io/. Select the repository and `app.py` as the entry point. Add `GEMINI_API_KEY` in the app's Secrets settings. Never commit your real secrets file.

## Notes
The local SQLite database is suitable for a learning/demo deployment. On ephemeral hosting, local database files may not be durable across restarts or redeployments. For a production multi-user app, use managed persistent storage and add authentication, per-user data isolation, rate limiting and usage controls.
