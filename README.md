Audio-Converter
===============

A small CLI tool that transcribes local audio files using the Deepgram SDK and saves a JSON transcript.

What it does
- Reads an audio file as bytes, sends it to Deepgram's transcription endpoint (model="nova-3").
- Writes full response to transcript.json and prints the top transcript text.

Quick setup
1. Install dependencies: pip install -r requirements.txt
2. Open audioconverter.py and replace API_KEY = "YOUR_DEEPGRAM_API_KEY_HERE" with your Deepgram API key.
3. Run: python audioconverter.py
4. When prompted, enter the audio file path (e.g., ./audio/sample.mp3). Output is saved to transcript.json and printed.

Notes
- Requires Python 3.9+. The project includes a virtualenv folder (stt_venv) — activate if desired.
- Main libraries: deepgram-sdk, httpx, pydantic.
- The script is minimal; for production, store API keys in environment variables and add error handling.

License
- No license specified.