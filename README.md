# 🎙️ Voice AI Assistant

A Python-based Voice AI Assistant that can:

- 🎤 Convert speech to text using OpenAI Whisper
- 🧠 Generate AI responses using Cohere
- 🔊 Convert AI responses back to speech

## Features

- Speech-to-Text (Whisper)
- AI Chat (Cohere)
- Text-to-Speech
- Audio file support (.m4a, .wav)

## Technologies

- Python
- OpenAI Whisper
- Cohere API
- FFmpeg
- python-dotenv

## Project Structure

```
voice-ai-assistant/
│
├── audio/
├── modules/
│   ├── record_audio.py
│   ├── speech_to_text.py
│   ├── llm.py
│   └── text_to_speech.py
│
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
COHERE_API_KEY=YOUR_API_KEY
```

Run:

```bash
python main.py
```

## Author

Hashim Almaramhi
