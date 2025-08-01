import google.generativeai as genai
import os

def generate_response(prompt: str, api_key: str) -> str:
    """Generate responses using Gemini Pro."""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')  # Use 'gemini-1.5-pro' for latest
    
    response = model.generate_content(prompt)
    return response.text