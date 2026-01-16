bookings = []

def create_booking(customer_name, model, date, time):
    booking = {
        "customer": customer_name,
        "model": model,
        "date": date,
        "time": time
    }
    bookings.append(booking)
    return booking
