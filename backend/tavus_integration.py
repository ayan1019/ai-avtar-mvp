import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

TAVUS_BASE_URL = "https://api.tavus.io/v1"

def clone_voice_and_face(video_path: str) -> str:
    """
    Upload video to Tavus for voice/face cloning
    Args:
        video_path: Path to the uploaded video file
    Returns:
        replica_id: Unique ID for the created avatar
    """
    try:
        headers = {
            "Authorization": f"Bearer {os.getenv['TAVUS_API_KEY']}",
            "Content-Type": "application/json"
        }
        
        # For local files, you would need to upload to a temporary URL first
        # This example assumes you're using a publicly accessible URL
        data = {
            "name": "user_avatar",
            "source_url": video_path  # Change this if using local files
        }
        
        response = requests.post(
            f"{TAVUS_BASE_URL}/replicas",
            json=data,
            headers=headers
        )
        response.raise_for_status()
        
        return response.json()["id"]
        
    except Exception as e:
        st.error(f"Tavus API Error: {str(e)}")
        return None

def generate_avatar_response(replica_id: str, text: str) -> str:
    """
    Make the AI avatar speak the response
    Args:
        replica_id: ID from clone_voice_and_face()
        text: The response text for the avatar to speak
    Returns:
        video_url: URL of the generated avatar video
    """
    try:
        headers = {
            "Authorization": f"Bearer {os.getenv['TAVUS_API_KEY']}",
            "Content-Type": "application/json"
        }
        
        data = {
            "replica_id": replica_id,
            "text": text,
            "config": {"realism": "high"}
        }
        
        response = requests.post(
            f"{TAVUS_BASE_URL}/replicas/speak",
            json=data,
            headers=headers
        )
        response.raise_for_status()
        
        return response.json()["video_url"]
        
    except Exception as e:
        st.error(f"Tavus API Error: {str(e)}")
        return None