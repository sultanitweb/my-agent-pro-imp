import os
import google.generativeai as genai

def setup_api_key():
    """
    Sets the Gemini API key from an environment variable.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("API key not found. Please set the GEMINI_API_KEY environment variable.")
    genai.configure(api_key=api_key)
    print("API key configured successfully. ✅")

def get_model(model_name: str):
    """
    Returns a GenerativeModel instance.
    """
    return genai.GenerativeModel(model_name)

    