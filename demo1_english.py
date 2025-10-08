#!/usr/bin/env python3
"""
Basic English ASR Demo for Workshop
Purpose: Learn Whisper basics with English audio
"""

import whisper
import json
import os
from datetime import datetime

def main():
    print("🔊 English ASR Demo - Starting...")
    print("=" * 50)
    
    # Create output directory if it doesn't exist
    os.makedirs("transcriptions", exist_ok=True)
    
    # Load the model (base model for speed)
    print("📥 Loading Whisper model (base)...")
    model = whisper.load_model("base")
    print("✅ Model loaded successfully!")
    
    # Audio file path
    audio_file = "audio_samples/sample_english.mp3"
    
    # Check if file exists
    if not os.path.exists(audio_file):
        print(f"❌ Audio file not found: {audio_file}")
        print("Please make sure the audio file exists in the audio_samples folder.")
        return
    
    print(f"🎵 Processing: {audio_file}")
    print("⏳ Transcribing... (this may take a moment)")
    
    # Transcribe with basic settings
    result = model.transcribe(
        audio_file,
        language="en",  # Force English
        verbose=True    # Show progress
    )
    
    # Display results
    print("\n" + "=" * 50)
    print("📝 TRANSCRIPTION RESULTS:")
    print("=" * 50)
    print(f"Detected language: {result['language']}")
    print(f"Confidence: {result.get('language_probability', 'N/A')}")
    print("\nFull Text:")
    print("-" * 30)
    print(result["text"])
    print("-" * 30)
    
    # Show segments with timestamps
    print("\n📊 Segments with timestamps:")
    for i, segment in enumerate(result["segments"]):
        start = segment["start"]
        end = segment["end"]
        text = segment["text"].strip()
        print(f"{i+1:2d}. [{start:6.1f}s - {end:6.1f}s] {text}")
    
    # Save results to file
    output_file = f"transcriptions/english_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Results saved to: {output_file}")
    
    # Also save plain text
    text_file = output_file.replace(".json", ".txt")
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    print(f"📄 Plain text saved to: {text_file}")
    
    # Performance info
    audio_duration = result["segments"][-1]["end"] if result["segments"] else 0
    print(f"\n⏱️  Audio duration: {audio_duration:.1f} seconds")
    print("🎯 Demo completed successfully!")

if __name__ == "__main__":
    main()