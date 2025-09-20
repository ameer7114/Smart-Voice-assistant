
Voice Assistant with Google Gemini API

This project is a Python-based voice assistant that uses speech recognition for user input, Google's Gemini AI for intelligent replies, and Windows PowerShell for text-to-speech output. It also supports simple commands like opening YouTube and exiting the program.

Features

- Voice input using microphone with SpeechRecognition library
- AI-powered responses using Google Gemini API (Gemini 1.5 Flash model)
- Text-to-speech on Windows using PowerShell and Microsoft Zira voice
- Web commands integrated (e.g., open YouTube)
- Continuous voice-driven interaction loop with error handling

Getting Started

Prerequisites

- Python 3.9 or later
- Windows OS with PowerShell (for TTS)
- Gemini API key from Google AI Studio
- Microphone for speech input

 Installation

1. Clone the repository or download the code files.
2. Install the required Python packages:
   ```
   pip install SpeechRecognition google-generativeai pyaudio
   ```
3. Set up your Gemini API key in `api_key.py`:
   ```python
   api_data = "YOUR_GEMINI_API_KEY"
   ```
4. Ensure PowerShell voice "Microsoft Zira Desktop" is installed and available.



Run the script:
```
python voice_assistant.py
```
The assistant will greet you and start listening for voice commands. Speak your query naturally. Say “open YouTube” to open YouTube in your browser or “bye bye” to exit.

- `Reply(question)`: Sends the question to Gemini API and returns AI-generated response.
- `speak(text)`: Uses Windows PowerShell TTS to read out responses.
- `takeCommand()`: Listens and converts speech to text using Google Speech-to-Text.
- Main loop: Continuously listens, processes with Gemini, speaks answer, and checks for commands.

 Notes

- Requires internet connection for Gemini API calls and speech recognition.
- Current TTS works on Windows only; needs adaptation for other OS.
- Feel free to extend for more commands and multi-language support.



References

- [Google Gemini API documentation](https://ai.google.dev/gemini-api/docs/quickstart)
- [SpeechRecognition Python library](https://pypi.org/project/SpeechRecognition/)
- [Microsoft Speech Synthesis via PowerShell](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-childitem)



This README provides an overview, setup steps, usage instructions, and potential notes to help users and contributors understand and run your assistant project.

[1](https://ai.google.dev/gemini-api/docs/quickstart)
[2](https://www.geeksforgeeks.org/artificial-intelligence/getting-started-with-google-gemini-with-python-api-integration-and-model-capabilities/)
[3](https://www.youtube.com/watch?v=qfWpPEgea2A)
[4](https://github.com/google-gemini/gemini-api-quickstart)
[5](https://www.listendata.com/2024/05/how-to-use-gemini-in-python.html)
[6](https://wandb.ai/onlineinference/Gemini/reports/The-Gemini-2-0-API-in-Python-quickstart-tutorial--Vmlldzo2MjU3OTQz)
[7](https://www.youtube.com/watch?v=CaxPa1FuHx4)
[8](https://cloud.google.com/vertex-ai/generative-ai/docs/start/quickstart)
[9](https://colab.research.google.com/github/google/generative-ai-docs/blob/main/site/en/tutorials/quickstart_colab.ipynb)