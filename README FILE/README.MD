# 🎤 Conversational Voice AI Chatbot

A fully functional **voice-to-voice conversational AI assistant** where you speak naturally, and the AI replies with natural voice, featuring a modern interface and real-time conversation.

---

## 📝 Project Overview

This project lets you talk to an AI assistant using your microphone, and it responds as if you were chatting with a human:

1. Press a button to record your question.
2. The browser records your voice.
3. The backend transcribes the audio into text (using AssemblyAI).
4. The text goes to Google Gemini for a smart AI reply.
5. The reply text is converted to speech using Murf AI.
6. The frontend plays back the AI’s voice and shows the conversation in text.

---

## ✨ Features

- 🎙 Single-tap record/stop button with pulsing animation.
- 🧠 Context-aware multi-turn conversations remembered via chat history.
- 🗣 Natural AI speech synthesis via Murf AI.
- 📝 Accurate speech-to-text transcription using AssemblyAI.
- 💬 Persistent, scrollable chat history display.
- 🌗 Light/Dark theme toggle with preference saved in `localStorage`.
- 🌀 Animated circular waveform shows while AI is processing replies.
- ⚠ Robust error handling with fallback voice replies on API failure.
- 📱 Responsive UI, works well on desktop and mobile.

---

## 🛠 Technologies Used

**Frontend**  
- HTML5, CSS3, JavaScript (Vanilla)  
- MediaRecorder API for microphone input capture  
- Fetch API for async server communication  
- SVG and CSS for animated waveforms and UI effects  

**Backend**  
- FastAPI (Python) web framework  
- AssemblyAI SDK for Speech-to-Text transcription  
- Google Gemini API for AI conversational replies  
- Murf AI API for Text-to-Speech synthesis  
- `requests` and `pydantic` for API calls and data validation  

---

## 📐 Architecture

```
[Frontend: Browser]
  🎤 Record voice → audio blob
  ➡ Send audio to backend

[Backend: FastAPI]
  1️⃣ AssemblyAI transcribes audio → text
  2️⃣ Google Gemini takes conversation history & replies with text
  3️⃣ Murf AI converts text reply → speech audio

[Frontend]
  - Receives transcript, AI text, and audio URL
  - Updates chat bubbles
  - Plays AI voice reply automatically
  - Shows animated waveform while AI is processing
```

---

## 📷 Screenshots

*(Add your screenshots by placing images in `/screenshots` and linking here)*

Example:  
![Dark Mode](screenshots/dark-mode.png)  
![Light Mode](screenshots/light-mode.png)  

---

## ⚙️ Environment Variables

Create a `.env` file or export these in your system environment:

```
MURF_API_KEY="your_murf_api_key"
ASSEMBLYAI_API_KEY="your_assemblyai_api_key"
GEMINI_API_KEY="your_gemini_api_key"
```

> The backend gracefully handles missing or invalid keys by responding with a fallback voice message.

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/voice-ai-chatbot.git
cd voice-ai-chatbot
```

### 2️⃣ Install backend dependencies

(Ensure Python 3.9 or newer is installed)

```
pip install -r requirements.txt
```

### 3️⃣ Start the FastAPI backend

```
uvicorn main:app --reload
```

The server will run at: [http://127.0.0.1:8000](http://127.0.0.1:8000)

### 4️⃣ Serve the frontend

Open a new terminal, then:

```
cd frontend
python -m http.server 8080
```

Open your browser and navigate to [http://localhost:8080](http://localhost:8080).

Grant microphone access when prompted.

---

## 📡 API Endpoints

**POST /agent/chat/{session_id}**  
- Accepts: Audio file in FormData (`file`)  
- Returns: JSON containing transcription, AI reply text, audio URL, and updated chat history

**GET /agent/chat/history/{session_id}**  
- Returns conversation history for the given session ID.

---

## 🧪 Testing & Usage Tips

- Speak clearly after pressing the record button, then stop recording to hear the AI respond.
- Use the Light/Dark theme toggle to suit your preference; setting is saved locally.
- Simulate API failures by removing API keys and observe fallback behavior with spoken error messages.
- Record multi-turn conversations to test chat memory and contextual replies.
- Watch for the animated circular waveform around your last message indicating AI is processing.

---

## 📌 Future Improvements

- React real-time waveform animation to microphone input volume.
- Add multilingual support for both STT and TTS.
- Enable conversation downloads and social sharing.
- Add user customization: voice options, avatars, and more.

---

## 📄 License

MIT License — feel free to use, modify, and share with attribution.


🙏 Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/)  
- [AssemblyAI](https://www.assemblyai.com/)  
- [Google Gemini](https://ai.google.dev/)  
- [Murf AI](https://murf.ai/)  

---

**Author:** NILESH KUMAR GUPTA
**Challenge:** #30DaysChallenge Voice AI Project


