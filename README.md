# Luna Transcribe

A tool that transcribes your speech to text using ElevenLabs API.

## Features

- Press and hold Alt+Shift to start recording
- Release to stop recording and send to ElevenLabs for transcription
- Transcribed text is automatically pasted at cursor position and copied to clipboard
- Console remains open to display status and allow for easy termination

## Installation

1. Install Python 3.8 or higher
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
3. Make sure your .env file is set up with your ElevenLabs API key

## Usage

1. Double-click `run_luna_transcribe.bat` to start the application
2. Press and hold Alt+Shift to begin recording
3. Speak clearly into your microphone
4. Release the keys when finished
5. Wait for transcription (usually takes a few seconds)
6. The text will automatically be pasted at your cursor position
7. To stop the application, press Ctrl+C in the console or close the console window

## Troubleshooting

- Make sure your microphone is properly connected and working
- Check that your ElevenLabs API key is valid and has sufficient credits
- Ensure all dependencies are properly installed