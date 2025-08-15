from typing import List, Optional
from pydantic import BaseModel

class TTSRequest(BaseModel):
    text: str

class TTSResponse(BaseModel):
    audio_url: Optional[str]

class TranscriptResponse(BaseModel):
    transcript: Optional[str]

class LLMQueryResponse(BaseModel):
    audio_url: Optional[str] = None
    llm_response_text: Optional[str] = ""
    transcript: Optional[str] = ""

class ChatMessage(BaseModel):
    role: str
    content: str

class AgentChatResponse(BaseModel):
    audio_url: Optional[str] = None
    llm_response_text: Optional[str] = ""
    transcript: Optional[str] = ""
    history: List[ChatMessage] = []

class ChatHistoryResponse(BaseModel):
    history: List[ChatMessage]
