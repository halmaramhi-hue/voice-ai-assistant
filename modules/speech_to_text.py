import whisper

# تحميل النموذج مرة واحدة
model = whisper.load_model("base")


def speech_to_text(audio_path):
    print("🎤 Processing audio...")

    result = model.transcribe(audio_path)

    text = result["text"]

    print("📝 Recognized Text:")
    print(text)

    return text