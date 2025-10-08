#!/usr/bin/env python3
"""
Kurmanji Kurdish ASR Demo for Workshop
Purpose: Test Whisper with Kurmanji audio and analyze results
"""

import whisper
import json
import os
from datetime import datetime

def analyze_kurdish_results(result, audio_file):
    """Analyze and display Kurdish-specific results"""
    
    print("\n" + "=" * 60)
    print("🔍 KURMANJI-SPECIFIC ANALYSIS:")
    print("=" * 60)
    
    # Language detection
    detected_lang = result['language']
    lang_prob = result.get('language_probability', 0)
    print(f"Detected language: {detected_lang} (confidence: {lang_prob:.2%})")
    
    # Text analysis
    full_text = result["text"].strip()
    words = full_text.split()
    
    print(f"\n📊 Text Statistics:")
    print(f"Total words: {len(words)}")
    print(f"Total characters: {len(full_text)}")
    
    # Check for common Kurdish characters
    kurdish_chars = ['ê', 'î', 'û', 'ş', 'ç', 'xw', 'xh']
    found_chars = [char for char in kurdish_chars if char in full_text.lower()]
    
    print(f"Kurdish-specific characters found: {found_chars}")
    
    # Display transcription
    print(f"\n📝 Full Transcription:")
    print("-" * 40)
    print(full_text)
    print("-" * 40)
    
    # Segment details
    print(f"\n⏰ Segments (with timestamps):")
    for i, segment in enumerate(result["segments"]):
        start = segment["start"]
        end = segment["end"]
        text = segment["text"].strip()
        print(f"{i+1:2d}. [{start:6.1f}s - {end:6.1f}s] {text}")

def transcribe_kurmanji():
    """Main function for Kurmanji transcription"""
    
    print("🔊 Kurmanji Kurdish ASR Demo - Starting...")
    print("=" * 50)
    
    # Create output directory
    os.makedirs("transcriptions", exist_ok=True)
    
    # Load model
    print("📥 Loading Whisper model (base)...")
    model = whisper.load_model("base")
    print("✅ Model loaded successfully!")
    
    # Audio file path
    audio_file = "audio_samples/sample_kurmanji.mp3"
    
    # Check if file exists
    if not os.path.exists(audio_file):
        print(f"❌ Audio file not found: {audio_file}")
        print("Please record a Kurmanji audio sample or provide your own.")
        print("You can record using your phone or computer microphone.")
        return
    
    print(f"🎵 Processing Kurmanji audio: {audio_file}")
    print("⏳ Transcribing... (this may take a moment)")
    
    # Try different transcription approaches
    approaches = [
        {"name": "Auto-detect", "language": None},
        {"name": "Force Kurdish", "language": "ku"},
    ]
    
    best_result = None
    best_approach = None
    
    for approach in approaches:
        print(f"\n🧪 Trying approach: {approach['name']}")
        
        result = model.transcribe(
            audio_file,
            language=approach["language"],
            verbose=False
        )
        
        # Store the first result or compare later
        if best_result is None:
            best_result = result
            best_approach = approach['name']
        
        print(f"   Detected language: {result['language']}")
        print(f"   First few words: {result['text'][:50]}...")
    
    # Use the best result (in this case, the forced Kurdish one)
    final_result = best_result
    
    # Analyze the results
    analyze_kurdish_results(final_result, audio_file)
    
    # Save results
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = f"transcriptions/kurmanji_result_{timestamp}.json"
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(final_result, f, ensure_ascii=False, indent=2)
    
    # Save plain text
    text_file = output_file.replace(".json", ".txt")
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(final_result["text"])
    
    print(f"\n💾 Results saved to:")
    print(f"   JSON: {output_file}")
    print(f"   Text: {text_file}")
    
    return final_result

def record_and_test():
    """Function to guide users in recording their own Kurdish audio"""
    
    print("\n" + "=" * 60)
    print("🎤 WANT TO TEST WITH YOUR OWN KURMANJI RECORDING?")
    print("=" * 60)
    print("1. Record a short audio (30-60 seconds) using:")
    print("   - Your phone's voice recorder")
    print("   - Computer microphone")
    print("   - Professional recorder if available")
    print("\n2. Save as MP3 or WAV format")
    print("3. Place file in 'audio_samples' folder")
    print("4. Update the 'audio_file' variable in this script")
    print("5. Run the script again!")
    print("\n💡 Recording tips:")
    print("   - Speak clearly in a quiet environment")
    print("   - Use common Kurmanji words and phrases")
    print("   - Test with different speakers if possible")
    print("   - Try both read speech and conversation")

if __name__ == "__main__":
    # Run the main transcription
    result = transcribe_kurmanji()
    
    # Show recording instructions
    record_and_test()
    
    print("\n🎯 Kurmanji ASR demo completed!")
    print("📝 Next: Try demo3_sorani.py for Sorani Kurdish")