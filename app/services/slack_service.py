import os
import requests

WEBHOOK = os.getenv("SLACK_WEBHOOK_URL")

def send_slack_alert(data):

    if not WEBHOOK:
        return

    try:
        ai_message = data["choices"][0]["message"]["content"]
    except Exception:
        ai_message = "Unable to parse AI response"

    payload = {
        "text": f"🚨 *AI Incident Alert*\\n\\n{ai_message}"
    }

    requests.post(WEBHOOK, json=payload)