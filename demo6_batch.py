# Batch Processing for Multiple Files

#!/usr/bin/env python3
"""
Batch Processing Demo for Workshop
Purpose: Process multiple audio files automatically
"""

import whisper
import os
import json
from datetime import datetime

def batch_process_kurdish_audio():
    """Process multiple Kurdish audio files in batch"""
    
    print("🔊 Batch Processing Demo - Kurdish Audio")
    print("=" * 50)
    
    # Load model once for all files
    print("📥 Loading Whisper model (base)...")
    model = whisper.load_model("base")
    print("✅ Model loaded successfully!")
    
    # Define audio folder
    audio_folder = "audio_samples"
    output_folder = "transcriptions/batch_results"
    os.makedirs(output_folder, exist_ok=True)
    
    # Get all audio files
    audio_extensions = ['.mp3', '.wav', '.m4a', '.flac']
    audio_files = []
    
    for file in os.listdir(audio_folder):
        if any(file.lower().endswith(ext) for ext in audio_extensions):
            audio_files.append(file)
    
    if not audio_files:
        print("❌ No audio files found in 'audio_samples' folder")
        print("Please add some audio files and run again.")
        return
    
    print(f"📁 Found {len(audio_files)} audio files:")
    for i, file in enumerate(audio_files, 1):
        print(f"   {i}. {file}")
    
    # Process each file
    results = {}
    
    for audio_file in audio_files:
        print(f"\n🔄 Processing: {audio_file}")
        
        file_path = os.path.join(audio_folder, audio_file)
        
        try:
            # Transcribe with Kurdish language forced
            result = model.transcribe(
                file_path,
                language="ku",  # Force Kurdish
                verbose=False
            )
            
            # Store results
            results[audio_file] = {
                'text': result['text'],
                'language': result['language'],
                'segments': result['segments']
            }
            
            print(f"   ✅ Done! Language: {result['language']}")
            print(f"   📝 First words: {result['text'][:60]}...")
            
        except Exception as e:
            print(f"   ❌ Error processing {audio_file}: {e}")
            results[audio_file] = {'error': str(e)}
    
    # Save batch results
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    batch_output = os.path.join(output_folder, f"batch_results_{timestamp}.json")
    
    with open(batch_output, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    # Also save individual text files
    for audio_file, result in results.items():
        if 'text' in result:
            text_filename = f"{os.path.splitext(audio_file)[0]}_transcript.txt"
            text_path = os.path.join(output_folder, text_filename)
            
            with open(text_path, "w", encoding="utf-8") as f:
                f.write(result['text'])
    
    print(f"\n💾 Batch results saved to: {batch_output}")
    print(f"📄 Individual text files saved in: {output_folder}")
    
    # Summary
    successful = sum(1 for r in results.values() if 'text' in r)
    print(f"\n📊 BATCH PROCESSING SUMMARY:")
    print(f"   Total files: {len(audio_files)}")
    print(f"   Successful: {successful}")
    print(f"   Failed: {len(audio_files) - successful}")
    
    return results

if __name__ == "__main__":
    batch_process_kurdish_audio()