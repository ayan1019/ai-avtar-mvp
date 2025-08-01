import streamlit as st
from backend.tavus_integration import clone_voice_and_face, generate_avatar_response
from backend.stt_whisper_local import record_and_transcribe
from backend.llm_gemini import generate_response
from backend.stt_whisper_local import record_and_transcribe

from dotenv import load_dotenv
import os

load_dotenv()  # Load .env file

TAVUS_API_KEY = os.getenv("TAVUS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# UI
st.title("AI Avatar Chatbot")

# 1. Upload Video for Cloning
video_file = st.file_uploader("Upload a video of yourself:", type=["mp4", "mov"])
if video_file:
    video_path = f"assets/uploads/{video_file.name}"
    with open(video_path, "wb") as f:
        f.write(video_file.read())
    
    # Clone voice/face
    replica_id = clone_voice_and_face(video_path)
    st.success(f"Avatar created! Replica ID: {replica_id}")

# 2. Real-Time Interaction
if st.button("Speak to Your AI Avatar"):
    # Step 1: Record & transcribe user's question
    question = record_and_transcribe(model_type="base")
    st.write(f"You asked: {question}")

    # Step 2: Generate GPT-4 response
    response = generate_response(question, GEMINI_API_KEY)
    st.write(f"AI says: {response}")

    # Step 3: Generate talking avatar video
    video_url = generate_avatar_response(replica_id, response, TAVUS_API_KEY)
    
    # Display the AI avatar response
    st.video(video_url)