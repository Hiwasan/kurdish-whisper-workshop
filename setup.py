#!/usr/bin/env python3
"""
Kurdish Whisper Workshop - Setup Script
Run this first to install everything automatically!
"""

import os
import sys
import subprocess
import importlib.util

def print_step(step_number, description):
    print(f"\n{'='*50}")
    print(f"STEP {step_number}: {description}")
    print(f"{'='*50}")

def check_python():
    """Check Python version"""
    print_step(1, "Checking Python Version")
    
    if sys.version_info < (3, 8):
        print(f"❌ Python 3.8 or newer required. You have: {sys.version}")
        return False
    else:
        print(f"✅ Python {sys.version.split()[0]} - OK")
        return True

def install_packages():
    """Install required packages"""
    print_step(2, "Installing Python Packages")
    
    try:
        print("📦 Installing Whisper and dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Package installation failed: {e}")
        print("💡 Try: pip install -r requirements.txt")
        return False

def create_folders():
    """Create necessary folders"""
    print_step(3, "Creating Project Folders")
    
    folders = [
        "audio_samples",
        "transcriptions", 
        "my_recordings",
        "outputs"
    ]
    
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            print(f"✅ Created: {folder}/")
        except Exception as e:
            print(f"❌ Could not create {folder}: {e}")
    
    return True

def verify_installation():
    """Verify everything works"""
    print_step(4, "Verifying Installation")
    
    # Test imports
    packages = {
        "whisper": "OpenAI Whisper",
        "torch": "PyTorch", 
        "pyaudio": "Audio Recording",
        "jiwer": "Evaluation"
    }
    
    all_ok = True
    for package, description in packages.items():
        try:
            importlib.import_module(package)
            print(f"✅ {description} - OK")
        except ImportError as e:
            print(f"❌ {description} - Failed: {e}")
            all_ok = False
    
    return all_ok

def download_sample_audio():
    """Provide instructions for getting sample audio"""
    print_step(5, "Audio Setup")
    
    print("🎵 To test the demos, you need audio files:")
    print("\nOption 1: Use your own audio files")
    print("   • Place .wav or .mp3 files in 'audio_samples/' folder")
    print("   • Update file paths in the demo scripts")
    
    print("\nOption 2: Record your own audio")
    print("   • Run: python record_kurdish.py")
    print("   • Follow the prompts to record Kurdish speech")
    
    print("\nOption 3: Download sample audio")
    print("   • Contact workshop organizer for sample files")
    print("   • Or use any short audio clips you have")
    
    return True

def main():
    """Main setup function"""
    print("🛠️  Kurdish Whisper Workshop - Setup")
    print("This will install everything you need automatically.\n")
    
    steps = [
        ("Python Check", check_python),
        ("Package Installation", install_packages),
        ("Folder Setup", create_folders),
        ("Installation Verification", verify_installation),
        ("Audio Setup", download_sample_audio)
    ]
    
    success = True
    for name, function in steps:
        if not function():
            print(f"\n❌ Setup failed at: {name}")
            success = False
            break
    
    if success:
        print("\n🎉 SETUP COMPLETED SUCCESSFULLY!")
        print("\n🚀 Next Steps:")
        print("1. Add audio files to 'audio_samples/' folder")
        print("2. Run: python demo1_english.py (test with English)")
        print("3. Run: python demo2_kurmanji.py (test with Kurdish)") 
        print("4. Run: python record_kurdish.py (record your own audio)")
        print("\n💡 Need help? Check the README.md file")
    else:
        print("\n❌ SETUP FAILED")
        print("Please check the errors above and try again.")
        print("You can also install manually: pip install -r requirements.txt")

if __name__ == "__main__":
    main()