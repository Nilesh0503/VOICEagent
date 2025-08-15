import assemblyai as aai
import os

aai.settings.api_key = os.getenv("ASSEMBLYAI_API_KEY", "6012b53a60f2474aa76ca93e6f97077a")

def transcribe_audio(audio_bytes: bytes):
    try:
        if not aai.settings.api_key:
            raise Exception("Missing AssemblyAI API key")
        transcript = aai.Transcriber().transcribe(audio_bytes).text.strip()
        return transcript if transcript else None
    except Exception as e:
        print(f"[ERROR] Transcription failed: {e}")
        return None
