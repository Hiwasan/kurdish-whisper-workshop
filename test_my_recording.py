#!/usr/bin/env python3
import whisper
import os

print("Testing Kurdish ASR with Your Recording")
print("=" * 50)

# Load model
model = whisper.load_model("base")
print("Model loaded")

# Use your recorded audio
audio_file = "my_recordings/test_kurdish.wav"

if os.path.exists(audio_file):
    print("Processing:", audio_file)
    
    # Try auto-detection first
    result = model.transcribe(audio_file)
    print("Detected language:", result["language"])
    print("Transcription:", result["text"])
    
    # Try forcing Kurdish
    print("\nTrying with forced Kurdish language:")
    result_ku = model.transcribe(audio_file, language="ku")
    print("Transcription (forced ku):", result_ku["text"])
    
else:
    print("Audio file not found:", audio_file)
    print("Run: python record_kurdish_simple.py first")
