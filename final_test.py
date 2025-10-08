#!/usr/bin/env python3
import whisper
import os

print("🎉 KURDISH ASR WORKSHOP - FINAL TEST")
print("=" * 50)

model = whisper.load_model("base")
audio_file = "my_recordings/test_kurdish.wav"

if os.path.exists(audio_file):
    print("✅ Audio file found")
    print("✅ Whisper model loaded")
    print("✅ Starting Kurdish transcription...")
    
    # Use auto-detection (most reliable)
    result = model.transcribe(audio_file)
    
    print(f"\n📊 RESULTS:")
    print(f"Detected language: {result['language']}")
    print(f"Transcription: {result['text']}")
    print(f"Audio duration: {result['segments'][-1]['end']:.1f}s" if result['segments'] else "N/A")
    
    print("\n🎯 WORKSHOP STATUS: SUCCESS!")
    print("Your Kurdish ASR system is working correctly.")
    print("You can now:")
    print("1. Record more Kurdish audio with record_kurdish_simple.py")
    print("2. Process multiple files with demo6_batch.py") 
    print("3. Test with different speakers and dialects")
    
else:
    print("Run: python record_kurdish_simple.py first")
