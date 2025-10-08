#!/usr/bin/env python3
import pyaudio
import wave
import os

def main():
    print("Kurdish Audio Recorder - Simple Version")
    print("=" * 40)
    
    # Create recordings folder
    os.makedirs("my_recordings", exist_ok=True)
    
    # Recording settings
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 16000
    DURATION = 10  # 10 seconds for testing
    
    p = pyaudio.PyAudio()
    
    print(f"Recording {DURATION} seconds of Kurdish audio...")
    print("Press Enter to start recording...")
    input()
    
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)
    
    print("RECORDING... Speak Kurdish now!")
    frames = []
    
    for i in range(0, int(RATE / CHUNK * DURATION)):
        data = stream.read(CHUNK)
        frames.append(data)
    
    print("Recording finished!")
    
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    # Save file
    filename = "my_recordings/test_kurdish.wav"
    wf = wave.open(filename, "wb")
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b"".join(frames))
    wf.close()
    
    print(f"Audio saved: {filename}")
    print("You can now test this file with: python demo2_kurmanji.py")

if __name__ == "__main__":
    main()
