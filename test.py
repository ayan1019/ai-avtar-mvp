import os
from dotenv import load_dotenv
import requests

load_dotenv()  # Load .env file

# Correct function call
api_key = os.getenv('TAVUS_API_KEY')
if not api_key:
    raise ValueError("TAVUS_API_KEY not found in environment variables")

headers = {"Authorization": f"Bearer {api_key}"}

try:
    response = requests.get(
        "https://api.tavus.io/v1/replicas",
        headers=headers,
        timeout=10
    )
    response.raise_for_status()
    print("Success! Response:", response.json())
except Exception as e:
    print("API Error:", str(e))