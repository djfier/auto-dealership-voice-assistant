from services.llm_service import get_llm
import json

class IntentAgent:
    def __init__(self):
        self.llm = get_llm()

    def extract(self, user_input: str):
        prompt = f"""
You are a production intent extraction engine.

Return STRICT JSON ONLY.

Allowed intents:
- start_booking
- ask_models
- confirm_model
- provide_datetime
- confirm_booking
- unknown

JSON schema:
{{
  "intent": string,
  "car_type": "SUV" | "Sedan" | null,
  "model": string | null,
  "date": string | null,
  "time": string | null
}}

User input:
"{user_input}"
"""
        try:
            response = self.llm.invoke(prompt)
            return json.loads(response.content)
        except Exception:
            return {
                "intent": "unknown",
                "car_type": None,
                "model": None,
                "date": None,
                "time": None
            }
