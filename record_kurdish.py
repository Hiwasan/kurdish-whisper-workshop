#!/usr/bin/env python3
import pyaudio
import wave
import os
from datetime import datetime

def record_audio(filename, duration=30, sample_rate=16000):
    CHUNK = 1024
    FORMAT = pyaudio.paInt16  # Fixed this line
    CHANNELS = 1
    
    p = pyaudio.PyAudio()
    
    print(\"🎤 Preparing to record...\")
    print(\"💡 Speak clearly in Kurdish when you see 'Recording...'\")
    input(\"Press Enter to start recording...\")
    
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=sample_rate,
                    input=True,
                    frames_per_buffer=CHUNK)
    
    print(\"🔴 RECORDING... (Speak now!)\")
    frames = []
    
    for i in range(0, int(sample_rate / CHUNK * duration)):
        data = stream.read(CHUNK)
        frames.append(data)
        
        # Show progress
        if i % 50 == 0:
            progress = (i * CHUNK / sample_rate)
            print(f\"⏱️  {progress:.1f}/{duration} seconds\")
    
    print(\"✅ Recording finished!\")
    
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    # Save as WAV file
    wf = wave.open(filename, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(sample_rate)
    wf.writeframes(b''.join(frames))
    wf.close()
    
    print(f\"💾 Audio saved as: {filename}\")

def main():
    print(\"🎤 Kurdish Audio Recorder for ASR Workshop\")
    print(\"=\" * 50)
    
    # Create recordings folder
    os.makedirs(\"my_recordings\", exist_ok=True)
    
    # Get recording details
    print(\"\\n📝 Recording Setup:\")
    dialect = input(\"Enter your Kurdish dialect (e.g., Kurmanji, Sorani): \").strip()
    speaker = input(\"Enter your initials or name: \").strip()
    duration = int(input(\"Recording duration in seconds (default 30): \") or \"30\")
    
    # Generate filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f\"my_recordings/{dialect}_{speaker}_{timestamp}.wav\"
    
    # Kurdish phrases for practice
    kurmanji_phrases = [
        \"Ez dixwazim bi kurdî axivim.\",
        \"Ev denggirtina min ya yekem e.\",
        \"Kurdî zimanekî xweş û kevnare.\",
        \"Em hevalên kurd in.\",
        \"Zimanê kurdî gelekî rengîn e.\"
    ]
    
    sorani_phrases = [
        \"من دهمهوێت به کوردی قسه بکه‌م.\",
        \"ئه‌مه یه‌کهم جاره‌یه دهنگ تۆمارده‌که‌م.\",
        \"کوردی زمانێکی جوان و که‌ڤنه‌.\",
        \"ئێمه هاوڕێی کوردین.\",
        \"زمانی کوردی زۆر ره‌نگینە.\"
    ]
    
    print(f\"\\n💬 Suggested {dialect} phrases to read:\")
    phrases = kurmanji_phrases if dialect.lower() == 'kurmanji' else sorani_phrases
    for i, phrase in enumerate(phrases, 1):
        print(f\"   {i}. {phrase}\")
    
    print(f\"\\n⏰ Will record for {duration} seconds\")
    print(\"🎯 Ready to record your Kurdish audio sample!\")
    
    # Start recording
    try:
        record_audio(filename, duration)
        
        print(f\"\\n🎉 Recording completed successfully!\")
        print(f\"📁 File saved: {filename}\")
        print(\"\\n🔬 Now you can test this file with the ASR demos:\")
        print(\"   - Run demo2_kurmanji.py (for Kurmanji)\")
        print(\"   - Run demo3_sorani.py (for Sorani)\")
        print(\"   - Update the audio_file path in the script\")
        
    except Exception as e:
        print(f\"❌ Recording failed: {e}\")
        print(\"💡 Make sure you have a microphone connected and permissions granted.\")

if __name__ == \"__main__\":
    main()
