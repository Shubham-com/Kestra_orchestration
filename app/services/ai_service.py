import os
import requests

API_KEY = os.getenv("OPENROUTER_API_KEY")

def analyze_logs(logs: str):

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "HTTP-Referer": "http://localhost",
        "X-Title": "kestra-aiops-platform",
        "Content-Type": "application/json"
    }

    data = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [
            {
                "role": "user",
                "content": (
                    f"Analyze this DevOps incident log. "
                    f"Provide severity, root cause, and recommendation: {logs}"
                )
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    return response.json()
