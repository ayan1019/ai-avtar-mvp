from faster_whisper import WhisperModel
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write

def record_and_transcribe(model_type="base"):
    """Record audio and transcribe using faster-whisper"""
    # 1. Record audio (5 seconds)
    fs = 44100  # Sample rate
    duration = 5  # Seconds
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    
    # 2. Save as WAV
    write("assets/uploads/input.wav", fs, recording)
    
    # 3. Load model (first run downloads the model)
    model = WhisperModel(
        model_type,
        device="cpu",        # Use "cuda" if you have MPS support
        compute_type="int8"  # Optimized for M1
    )
    
    # 4. Transcribe
    segments, _ = model.transcribe("assets/uploads/input.wav")
    return " ".join(segment.text for segment in segments)