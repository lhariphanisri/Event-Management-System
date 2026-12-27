import json
import os
from datetime import datetime

FILE = "event_data.json"

# Default Events
events = [
    {"id": 1, "name": "Wedding", "price": 50000},
    {"id": 2, "name": "Birthday Party", "price": 15000},
    {"id": 3, "name": "Corporate Event", "price": 25000},
    {"id": 4, "name": "College Fest", "price": 30000},
    {"id": 5, "name": "Music Concert", "price": 40000}
]

bookings = []


def load_data():
    """Load previously saved events and bookings."""
    global events, bookings

    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                events = data.get("events", events)
                bookings = data.get("bookings", [])
        except (json.JSONDecodeError, OSError):
            print("Could not read saved data. Starting with defaults.")


def save_data():
    """Save events and bookings to a JSON file."""
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump({"events": events, "bookings": bookings}, f, indent=4)


def view_events():
    print("\\n========== AVAILABLE EVENTS ==========")
    for event in events:
        print(
            f"ID: {event['id']} | Event: {event['name']} | "
            f"Price: Rs. {event['price']:.2f}"
        )


def add_event():
    print("\\n========== ADD EVENT ==========")
    name = input("Enter event name: ").strip()
    if not name:
        print("Event name cannot be empty.")
        return

    try:
        price = float(input("Enter event price: Rs. "))
        if price <= 0:
            print("Price must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid price.")
        return

    event_id = max((e["id"] for e in events), default=0) + 1
    events.append({"id": event_id, "name": name, "price": price})
    save_data()
    print(f"Event added successfully. Event ID: {event_id}")


def book_event():
    print("\\n========== BOOK EVENT ==========")
    view_events()

    try:
        event_id = int(input("\\nEnter Event ID: "))
    except ValueError:
        print("Invalid Event ID.")
        return

    event = next((e for e in events if e["id"] == event_id), None)
    if event is None:
        print("Event not found.")
        return

    customer = input("Enter customer name: ").strip()
    phone = input("Enter phone number: ").strip()
    date_text = input("Enter event date (DD-MM-YYYY): ").strip()

    if not customer or not phone:
        print("Customer name and phone cannot be empty.")
        return

    try:
        event_date = datetime.strptime(date_text, "%d-%m-%Y").date()
        if event_date < datetime.today().date():
            print("Event date cannot be in the past.")
            return
        guests = int(input("Enter number of guests: "))
        if guests <= 0:
            print("Number of guests must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid date and guest count.")
        return

    base_price = float(event["price"])
    guest_charge = guests * 100
    total = base_price + guest_charge
    advance = total * 0.30
    balance = total - advance

    booking_id = max((b["booking_id"] for b in bookings), default=1000) + 1
    booking = {
        "booking_id": booking_id,
        "customer": customer,
        "phone": phone,
        "event": event["name"],
        "date": date_text,
        "guests": guests,
        "base_price": base_price,
        "guest_charge": guest_charge,
        "total": total,
        "advance": advance,
        "balance": balance,
        "status": "Confirmed"
    }

    bookings.append(booking)
    save_data()

    print("\\n========== BOOKING RECEIPT ==========")
    print("Booking ID:", booking_id)
    print("Customer:", customer)
    print("Phone:", phone)
    print("Event:", event["name"])
    print("Date:", date_text)
    print("Guests:", guests)
    print(f"Base price: Rs. {base_price:.2f}")
    print(f"Guest charge: Rs. {guest_charge:.2f}")
    print(f"Total amount: Rs. {total:.2f}")
    print(f"Advance (30%): Rs. {advance:.2f}")
    print(f"Balance: Rs. {balance:.2f}")
    print("Status: Confirmed")


def view_bookings():
    print("\\n========== ALL BOOKINGS ==========")
    if not bookings:
        print("No bookings available.")
        return

    for booking in bookings:
        print("----------------------------------")
        print("Booking ID:", booking["booking_id"])
        print("Customer:", booking["customer"])
        print("Event:", booking["event"])
        print("Date:", booking["date"])
        print(f"Total: Rs. {booking['total']:.2f}")
        print("Status:", booking["status"])


def search_booking():
    try:
        booking_id = int(input("Enter Booking ID: "))
    except ValueError:
        print("Invalid Booking ID.")
        return

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            print("\\nBooking found:")
            for key, value in booking.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
            return

    print("Booking not found.")


def cancel_booking():
    try:
        booking_id = int(input("Enter Booking ID to cancel: "))
    except ValueError:
        print("Invalid Booking ID.")
        return

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            if booking["status"] == "Cancelled":
                print("This booking is already cancelled.")
                return
            booking["status"] = "Cancelled"
            save_data()
            print("Booking cancelled successfully.")
            return

    print("Booking not found.")


def main():
    load_data()

    while True:
        print("\\n====================================")
        print("       EVENT MANAGEMENT SYSTEM")
        print("====================================")
        print("1. View Events")
        print("2. Add Event")
        print("3. Book Event")
        print("4. View Bookings")
        print("5. Search Booking")
        print("6. Cancel Booking")
        print("7. Exit")
        print("====================================")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            view_events()
        elif choice == "2":
            add_event()
        elif choice == "3":
            book_event()
        elif choice == "4":
            view_bookings()
        elif choice == "5":
            search_booking()
        elif choice == "6":
            cancel_booking()
        elif choice == "7":
            print("Thank you for using Event Management System!")
            break
        else:
            print("Invalid choice. Please select 1 to 7.")


if __name__ == "__main__":
    main()
