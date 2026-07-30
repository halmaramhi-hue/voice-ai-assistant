from modules.record_audio import record_audio
from modules.speech_to_text import speech_to_text
from modules.llm import ask_llm
from modules.text_to_speech import speak

print("🤖 Voice Assistant Started")
print("Say 'exit' to stop.\n")

while True:

    audio_path = record_audio()

    text = speech_to_text(audio_path)

    if text.strip().lower() == "exit":
        print("Goodbye!")
        break

    print(f"\nYou: {text}")

    response = ask_llm(text)

    print(f"\nAssistant: {response}")

    speak(response)
