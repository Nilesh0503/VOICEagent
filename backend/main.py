import os
from typing import List, Dict
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from schemas import (
    TTSRequest, TTSResponse, TranscriptResponse,
    LLMQueryResponse, AgentChatResponse, ChatHistoryResponse
)
from services.stt_service import transcribe_audio
from services.tts_service import murf_tts, fallback_tts
from services.llm_service import gemini_reply

# ===== INIT FASTAPI =====
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production!
    allow_methods=["*"],
    allow_headers=["*"],
)

chat_histories: Dict[str, List[Dict[str, str]]] = {}

def get_or_create_chat_history(session_id: str) -> List[Dict[str, str]]:
    if session_id not in chat_histories:
        chat_histories[session_id] = []
    return chat_histories[session_id]

# ===== ENDPOINTS =====

@app.post("/tts", response_model=TTSResponse)
def generate_tts(request: TTSRequest):
    audio_url = murf_tts(request.text)
    if not audio_url:
        audio_url = fallback_tts()
    if not audio_url:
        raise HTTPException(status_code=502, detail="TTS failed, no audio generated")
    return TTSResponse(audio_url=audio_url)

@app.post("/tts/echo", response_model=LLMQueryResponse)
async def tts_echo(file: UploadFile = File(...)):
    audio_data = await file.read()
    if not audio_data:
        raise HTTPException(status_code=400, detail="No audio data")
    transcript = transcribe_audio(audio_data)
    if not transcript:
        return LLMQueryResponse(audio_url=fallback_tts(), transcript="")
    audio_url = murf_tts(transcript) or fallback_tts()
    return LLMQueryResponse(audio_url=audio_url, transcript=transcript)

@app.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        path = os.path.join("uploads", file.filename)
        os.makedirs("uploads", exist_ok=True)
        with open(path, "wb") as f:
            f.write(contents)
        return {"filename": file.filename, "size_bytes": len(contents)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/transcribe/file", response_model=TranscriptResponse)
async def transcribe_file(file: UploadFile = File(...)):
    audio_data = await file.read()
    transcript = transcribe_audio(audio_data)
    return TranscriptResponse(transcript=transcript or "")

@app.post("/llm/query", response_model=LLMQueryResponse)
async def llm_query(file: UploadFile = File(...)):
    audio_data = await file.read()
    if not audio_data:
        raise HTTPException(status_code=400, detail="No audio")
    transcript = transcribe_audio(audio_data)
    if not transcript:
        return LLMQueryResponse(audio_url=fallback_tts(), llm_response_text="", transcript="")
    ai_text = gemini_reply(transcript)
    if not ai_text:
        return LLMQueryResponse(audio_url=fallback_tts(), llm_response_text="", transcript=transcript)
    audio_url = murf_tts(ai_text) or fallback_tts()
    return LLMQueryResponse(audio_url=audio_url, llm_response_text=ai_text, transcript=transcript)

@app.post("/agent/chat/{session_id}", response_model=AgentChatResponse)
async def agent_chat(session_id: str, file: UploadFile = File(...)):
    audio_data = await file.read()
    if not audio_data:
        raise HTTPException(status_code=400, detail="No audio")
    transcript = transcribe_audio(audio_data)
    history = get_or_create_chat_history(session_id)
    if not transcript:
        return AgentChatResponse(
            audio_url=fallback_tts(),
            llm_response_text="",
            transcript="",
            history=history,
        )
    history.append({"role": "user", "content": transcript})
    ai_text = gemini_reply(history)
    if not ai_text:
        return AgentChatResponse(
            audio_url=fallback_tts(),
            llm_response_text="",
            transcript=transcript,
            history=history,
        )
    history.append({"role": "assistant", "content": ai_text})
    audio_url = murf_tts(ai_text) or fallback_tts()
    return AgentChatResponse(
        audio_url=audio_url,
        llm_response_text=ai_text,
        transcript=transcript,
        history=history,
    )

@app.get("/agent/chat/history/{session_id}", response_model=ChatHistoryResponse)
def get_chat_history(session_id: str):
    return ChatHistoryResponse(history=chat_histories.get(session_id, []))

@app.get("/")
def root():
    return {"message": "FastAPI server running with robust error handling."}
