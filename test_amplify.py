# test_amplify_fixed.py
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

def make_llm_request(user_message, system_message=None):
    api_key = os.getenv("AMPLIFY_API_KEY")
    if not api_key:
        raise RuntimeError("AMPLIFY_API_KEY not set in environment variables")

    url = "https://prod-api.vanderbilt.ai/chat"
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}

    # Build messages like in your working chat.py
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})

    payload = {
        "data": {
            "temperature": 0.5,
            "max_tokens": 4096,
            "messages": messages,
            "dataSources": [],
            "options": {
                "ragOnly": False,
                "skipRag": True,
                "model": {"id": "gpt-4o-mini"},
                "prompt": user_message,  # optional duplicate
            },
        }
    }

    resp = requests.post(url, headers=headers, data=json.dumps(payload), timeout=30)

    if resp.status_code != 200:
        raise RuntimeError(f"Amplify error {resp.status_code}: {resp.text[:200]}")

    resp_data = resp.json()
    output = resp_data.get("data", "")
    if not output:
        print("⚠️ Empty response from Amplify")
    return output


if __name__ == "__main__":
    try:
        result = make_llm_request(
            user_message="Please provide 1 sentence brief explanation of quantum mechanics and its applications.",
            system_message="Return only plain text with no formatting."
        )
        print("=== Amplify Response ===")
        print(result)
    except Exception as e:
        print(f"❌ Error: {e}")
