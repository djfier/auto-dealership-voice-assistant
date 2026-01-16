from agents.intent_agent import IntentAgent
from agents.knowledge_agent import KnowledgeAgent
from agents.booking_agent import BookingAgent
from services.memory import ConversationMemory
from services.session_store import session_store

class ConversationOrchestrator:
    def __init__(self):
        self.intent_agent = IntentAgent()
        self.knowledge_agent = KnowledgeAgent()
        self.booking_agent = BookingAgent()

    def handle(self, user_input: str, session_id: str):
        session_state = session_store.get_memory(session_id)
        memory = ConversationMemory(session_state)

        parsed = self.intent_agent.extract(user_input)

        for key in ["car_type", "model", "date", "time"]:
            if parsed.get(key):
                memory.update(key, parsed[key])

        intent = parsed["intent"]

        # Start booking
        # Start booking
        if intent == "start_booking":
            car_type = memory.get("car_type")

            if car_type:
                models = self.knowledge_agent.get_models_by_type(car_type)
                names = [m["name"] for m in models]
                return (
                    f"We have the following {car_type}s available: "
                    f"{', '.join(names)}. Which one would you like?"
                )

            return "Sure. What type of car are you interested in? SUV or Sedan?"

        # Model selected
        if intent == "confirm_model":
            return "Please tell me your preferred date and time for the test drive."

        # Date/time provided
        if intent == "provide_datetime":
            return "Got it. Should I go ahead and book the test drive?"

        # FINAL booking (GUARDED)
        if intent == "confirm_booking":
            model = memory.get("model")
            date = memory.get("date")
            time = memory.get("time")

            if not model:
                return "Please select a car model first."

            if not date or not time:
                return "Please provide the date and time for the test drive."

            booking = self.booking_agent.book_test_drive(
                customer="Guest",
                model=model,
                date=date,
                time=time
            )

            session_store.clear(session_id)

            return (
                f"Your test drive for {booking['model']} "
                f"is scheduled on {booking['date']} at {booking['time']}."
            )

        return "How can I assist you with booking a test drive?"
