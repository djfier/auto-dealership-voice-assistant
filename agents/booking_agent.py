# Booking Agent
from db.bookings import create_booking

class BookingAgent:
    def book_test_drive(self, customer, model, date, time):
        return create_booking(customer, model, date, time)
