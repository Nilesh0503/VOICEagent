import os
import requests

MURF_API_KEY = os.getenv("MURF_API_KEY", "ap2_fb644310-c006-49c8-a13d-7226f2260dac")
MURF_TTS_API_URL = "https://api.murf.ai/v1/speech/generate-with-key"

def murf_tts(text: str):
    try:
        if not MURF_API_KEY:
            raise Exception("Missing Murf API key")
        if not text.strip():
            raise Exception("Empty text for Murf")
        headers = {"api-key": MURF_API_KEY, "Content-Type": "application/json"}
        payload = {"text": text.strip(), "voiceId": "en-US-marcus", "format": "MP3"}
        resp = requests.post(MURF_TTS_API_URL, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        res_json = resp.json()
        print(f"[DEBUG] Murf response: {res_json}")
        return res_json.get("audioFile")
    except Exception as e:
        print(f"[ERROR] Murf TTS failed: {e}")
        return None

def fallback_tts():
    """Return fallback audio_url or None."""
    return murf_tts("I'm having trouble connecting right now")
