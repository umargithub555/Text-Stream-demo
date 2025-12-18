# Real-Time Speech Stream Processor

A Python application that captures live audio, transcribes it in real-time using Vosk, saves the audio to disk, and broadcasts the transcription to a connected JavaScript web client over WebSockets.

## Features
- **Live Transcription**: Offline, real-time speech-to-text using Vosk.
- **WebSocket Broadcast**: Sends text to any connected client instantly.
- **Audio Recording**: Simultaneously saves raw audio to `recording.wav`.
- **Web Client**: Includes a dark-mode, auto-reconnecting browser interface.

## Prerequisites

- **Python 3.13+**
- **Microphone**: A working audio input device.
- **Vosk Model**: You must download a language model.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *Note: On Windows, passing `pyaudio` installation might require `pip install pipwin && pipwin install pyaudio` if the standard pip install fails.*

2. **Download Vosk Model**
   - Go to [Vosk Models](https://alphacephei.com/vosk/models).
   - Download a lightweight model, e.g., `vosk-model-small-en-us-0.15`.
   - Extract the archive in this folder.
   - **Rename the extracted folder to `model`**.
   
   Your directory should look like this:
   ```
   /
   ├── model/ (extracted files inside)
   ├── src/
   ├── web/
   ├── requirements.txt
   └── README.md
   ```

## Running the Application

1. **Start the Python Server**
   ```bash
   python src/main.py
   ```
   You should see logs indicating the model is loading and the server has started.

2. **Start the Client**
   - Simply open `web/index.html` in your web browser.
   - You should see the status change to **Connected**.

3. **Use**
   - Speak into your microphone.
   - Watch the text appear in the browser in real-time.
   - A `recording.wav` file will be created in the project root.

## Architecture

- **`src/main.py`**: Entry point. Manages the asyncio event loop.
- **`src/audio.py`**: Handles PyAudio stream in a background thread to prevent blocking.
- **`src/transcriber.py`**: Wraps the Vosk API. Processes audio chunks.
- **`src/server.py`**: Asyncio WebSocket server. Broadcasts JSON messages.
- **`web/`**: Contains the frontend logic.

## Configuration

- **Port**: Default is `8765` (change in `src/main.py` and `web/app.js`).
- **Audio Fmt**: Defaults to 16kHz Mono (standard for Vosk).
