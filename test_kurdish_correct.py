#!/usr/bin/env python3
import whisper
import os

print("Testing Kurdish ASR - Correct Language Codes")
print("=" * 50)

# Load model
model = whisper.load_model("base")
print("Model loaded")

# Use your recorded audio
audio_file = "my_recordings/test_kurdish.wav"

if os.path.exists(audio_file):
    print("Processing:", audio_file)
    
    # Whisper language codes for Kurdish variants
    language_codes = {
        "Auto-detect": None,
        "Kurdish (general)": "kmr",  # Kurmanji
        "Arabic script": "ar",       # For Sorani
        "Persian": "fa"              # Fallback
    }
    
    for name, code in language_codes.items():
        print(f"\n--- Testing: {name} ---")
        if code:
            try:
                result = model.transcribe(audio_file, language=code)
                print(f"Language: {result['language']}")
                print(f"Transcription: {result['text']}")
            except:
                print(f"Language code '{code}' not supported")
        else:
            result = model.transcribe(audio_file)
            print(f"Detected: {result['language']}")
            print(f"Transcription: {result['text']}")
    
else:
    print("Audio file not found")
