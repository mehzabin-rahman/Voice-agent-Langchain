import pyttsx3
import speech_recognition as sr

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# Text-to-speech
engine = pyttsx3.init()

# Speech-to-text
recognizer = sr.Recognizer()

# LLM (Ollama)
llm = ChatOllama(model="llama3.1")

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except:
            print("⚠️ Didn't catch that.")
            return None

def main():
    print("🤖 Voice Assistant Ready — say 'quit' to stop.")

    while True:
        user_text = listen()
        if not user_text:
            continue

        if user_text.lower() == "quit":
            speak("Goodbye!")
            break

        # Send to Llama
        response = llm.invoke([HumanMessage(content=user_text)])
        reply = response.content

        print(f"Bot: {reply}")
        speak(reply)

if __name__ == "__main__":
    main()
