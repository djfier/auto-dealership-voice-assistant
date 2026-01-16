# Conversation Agent
from services.llm_service import get_llm
from agents.knowledge_agent import KnowledgeAgent
from agents.booking_agent import BookingAgent

class ConversationAgent:
    def __init__(self):
        self.llm = get_llm()
        self.knowledge_agent = KnowledgeAgent()
        self.booking_agent = BookingAgent()

    def process(self, user_input: str):
        if "test drive" not in user_input.lower():
            return "I can help you book a test drive. What vehicle are you interested in?"

        if "suv" in user_input.lower():
            models = self.knowledge_agent.get_models_by_type("SUV")
            model_names = [m["name"] for m in models]
            return f"We have the following SUVs available: {', '.join(model_names)}. Which one would you like?"

        if "azure x5" in user_input.lower():
            booking = self.booking_agent.book_test_drive(
                customer="Guest",
                model="Azure X5",
                date="Tomorrow",
                time="11:00 AM"
            )
            return f"Your test drive for {booking['model']} is booked for {booking['date']} at {booking['time']}."

        return "Could you please clarify your request?"
