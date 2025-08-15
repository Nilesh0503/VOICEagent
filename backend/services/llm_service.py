import google.genai as genai
import os
from typing import List, Dict, Union

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyDDKvLSt5D587RlesCZXv9hjsZH_3X0Tgw")
gemini_client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

def gemini_reply(content: Union[str, List[Dict[str, str]]]):
    try:
        if not gemini_client:
            raise Exception("Missing Gemini API key/client")
        if isinstance(content, list):
            formatted = [
                {"role": "user" if m["role"] == "user" else "model", "parts": [{"text": m["content"]}]}
                for m in content
            ]
        else:
            formatted = [{"role": "user", "parts": [{"text": content}]}]
        resp = gemini_client.models.generate_content(
            model="gemini-1.5-flash",
            contents=formatted
        )
        ai_text = getattr(resp, "text", str(resp)).strip()
        return ai_text if ai_text else None
    except Exception as e:
        print(f"[ERROR] Gemini failed: {e}")
        return None
