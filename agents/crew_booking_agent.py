from crewai import Agent

def create_booking_agent():
    return Agent(
        role="Booking Agent",
        goal="Schedule test drives accurately",
        backstory="Responsible for dealership calendar bookings",
        verbose=True,
        allow_delegation=False
    )
