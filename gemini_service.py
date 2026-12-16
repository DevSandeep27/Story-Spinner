"""Gemini API wrapper for StorySpinner."""
import streamlit as st
from google import genai
from google.genai import types

DEFAULT_MODEL = "gemini-3.8-flash"


def get_client():
    """Create a Gemini client using Streamlit Secrets or an environment variable."""
    try:
        api_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        api_key = ""
    if not api_key:
        import os
        api_key = os.getenv("GEMINI_API_KEY", "")
    if not api_key:
        raise ValueError("Gemini API key not found. Add GEMINI_API_KEY to .streamlit/secrets.toml.")
    return genai.Client(api_key=api_key)


def generate_text(prompt: str, temperature: float = 0.8, max_tokens: int = 2500) -> str:
    """Send a prompt to Gemini and return generated text."""
    client = get_client()
    try:
        response = client.models.generate_content(
            model=DEFAULT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
            ),
        )
        result = response.text
        if not result:
            raise RuntimeError("Gemini returned an empty response. Try a different prompt.")
        return result.strip()
    except Exception as exc:
        raise RuntimeError(f"Gemini request failed: {exc}") from exc
