import os
import sys
import time
import tempfile
import keyboard
import requests
import pyperclip
import pyautogui
import sounddevice as sd
import soundfile as sf
import numpy as np
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Configuration
SAMPLE_RATE = 44100  # Hz
CHANNELS = 1  # Mono
HOTKEY = "alt+shift"  # Alt + Shift
RECORDING_INDICATOR = "[Recording...]"

def record_audio():
    """Record audio until the hotkey is released"""
    print(RECORDING_INDICATOR)
    
    # Start recording
    audio_data = []
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS) as stream:
        # Record until key is released
        while keyboard.is_pressed(HOTKEY):
            audio_chunk, overflowed = stream.read(SAMPLE_RATE // 10)  # 0.1 seconds chunks
            if not overflowed:
                audio_data.append(audio_chunk)
            time.sleep(0.01)
    
    if not audio_data:
        print("No audio recorded")
        return None
    
    # Combine all audio chunks
    audio = np.concatenate(audio_data, axis=0)
    
    # Save to temporary file
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
        temp_filename = temp_file.name
        sf.write(temp_filename, audio, SAMPLE_RATE)
    
    print(f"Recording stopped. Audio saved to temporary file: {temp_filename}")
    return temp_filename

def transcribe_audio(audio_file):
    """Send audio to ElevenLabs for transcription"""
    url = "https://api.elevenlabs.io/v1/speech-to-text"
    
    headers = {
        "xi-api-key": API_KEY
    }
    
    data = {
        "model_id": "scribe_v1",
    }
    
    files = {
        "file": open(audio_file, "rb")
    }
    
    print("Sending audio to ElevenLabs for transcription...")
    response = requests.post(url, headers=headers, data=data, files=files)
    
    # Close the file
    files["file"].close()
    
    # Delete the temporary file
    os.unlink(audio_file)
    
    if response.status_code == 200:
        result = response.json()
        transcription = result.get("text", "")
        print(f"Transcription: {transcription}")
        return transcription
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None

def paste_text(text):
    """Copy text to clipboard and paste at current cursor position"""
    if not text:
        return
        
    # Copy to clipboard
    pyperclip.copy(text)
    
    # Paste at cursor position
    pyautogui.hotkey('ctrl', 'v')
    
    print("Text pasted to cursor position and available in clipboard")

def main():
    print("Luna Transcribe started")
    print(f"Press and hold {HOTKEY} to start recording, release to transcribe")
    
    while True:
        try:
            # Wait for hotkey to be pressed
            keyboard.wait(HOTKEY)
            
            # Record audio while hotkey is held
            audio_file = record_audio()
            
            if audio_file:
                # Transcribe audio
                transcription = transcribe_audio(audio_file)
                
                # Paste text at cursor position
                if transcription:
                    paste_text(transcription)
            
        except KeyboardInterrupt:
            print("Exiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    print("Luna Transcribe stopped")

if __name__ == "__main__":
    main()