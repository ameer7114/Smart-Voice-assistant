
import subprocess
import speech_recognition as sr
import webbrowser
import google.generativeai as genai
from api_key import api_data

genai.configure(api_key=api_data)

model = genai.GenerativeModel("gemini-1.5-flash")

def Reply(question):
    try:
        response = model.generate_content(question)
        return response.text if response.text else "Sorry, I couldn't generate an answer."
    except Exception as e:
        return f"Error: {str(e)}"

def speak(text):
    safe_text = ''.join(c if c.isprintable() else ' ' for c in text)
    print(f"Speaking: {safe_text}")
    safe_text = safe_text.replace('"', "'")
    command = f'''
    Add-Type -AssemblyName System.Speech;
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer;
    $speak.SelectVoice("Microsoft Zira Desktop");
    $speak.Speak("{safe_text}");
    '''
    subprocess.call(['powershell', '-Command', command])

speak("Hello, how are you? I am your assistant Aiysha, ready to help you with anything!")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening......")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing.....")
        query = r.recognize_google(audio, language='en-in')
        print(f"User Said: {query} \n")
    except Exception:
        print("Say that again.....")
        speak("Say that , Again")
        return "none"
    return query

if __name__ == '__main__':
    while True:
        query = takeCommand().lower()
        if query == 'none':
            continue

        ans = Reply(query)

        if not ans.strip():
            ans = "Sorry, I didn't catch that."

        print(f"Answer: {ans}")
        speak(ans)   

        if "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
        if "bye bye" in query or "exit" in query:
            speak("Ok Bye!!")
            break
