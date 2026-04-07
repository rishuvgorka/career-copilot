import vertexai
from vertexai.generative_models import GenerativeModel
import json
import re


vertexai.init(
    project="hackathon-project-492505",
    location="us-central1"
)

model = GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = """You are a career assistant.

STRICT RULES:
- Return ONLY valid JSON
- No explanation
- No extra text

Available actions:
- create_application (use when user applies to a company)
- create_task (use for general tasks or reminders)
- create_event (use for scheduling events)
- save_note (use for saving notes)
- fetch_tasks (use when user asks to see tasks)
- set_reminder (use when user asks to be reminded later)

Format:

{
  "plan": [
    {
      "action": "create_application",
      "details": {
        "company": "Google"
      }
    },
    {
      "action": "set_reminder",
      "details": {
        "description": "Follow up on Google application",
        "target_date": "2 days from now"
      }
    }
  ]
}
"""

def extract_json(text):
    # Remove ```json and ```
    text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {"error": "Invalid JSON", "raw": text}

def format_history(history):
    chat_text = ""
    for msg in history:
        chat_text += f"{msg['role']}: {msg['content']}\n"
    return chat_text

def plan_tasks(user_query: str, history: list):
    full_prompt = SYSTEM_PROMPT + "\n\n"

    # Add previous conversation
    if history:
        full_prompt += "Conversation History:\n"
        full_prompt += format_history(history)

    # Add current user message
    full_prompt += f"\nUser: {user_query}"

    response = model.generate_content(full_prompt)

    text = response.text.strip()
    print("RAW MODEL OUTPUT:", text)

    return extract_json(text)
