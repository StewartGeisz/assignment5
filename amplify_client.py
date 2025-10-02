import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = "https://prod-api.vanderbilt.ai"


def validate_api_key():
    API_KEY = os.getenv("AMPLIFY_API_KEY")
    if not API_KEY:
        raise EnvironmentError("AMPLIFY_API_KEY not set")
    return API_KEY


def get_headers():
    api_key = validate_api_key()
    return {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}


def chat_with_amplify(model, temperature, max_tokens, message, system_message=None):
    """
    Sends plain text to Amplify and returns raw JSON response.
    """
    headers = get_headers()
    chat_url = f"{BASE_URL}/chat"

    # Build messages
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": message})

    payload = {
        "data": {
            "temperature": temperature,
            "max_tokens": max_tokens,
            "messages": messages,
            "dataSources": [],
            "options": {
                "ragOnly": False,
                "skipRag": True,
                "model": {"id": model},
                "prompt": message,  # duplicate, but messages drive it
            },
        }
    }

    try:
        resp = requests.post(chat_url, headers=headers, data=json.dumps(payload), timeout=60)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"❌ Amplify chat request failed: {e}")
        return None
