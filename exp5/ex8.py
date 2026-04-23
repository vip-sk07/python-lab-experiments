trains = {
    101: ("Express A", "City1", "City2", 150),
    102: ("Express B", "City2", "City3", 200),
    103: ("Express C", "City3", "City4", 250),
    104: ("Local X", "City1", "City3", 100),
    105: ("Local Y", "City2", "City4", 120),
}
bookings = {}
pnr_counter = 1000
def search_trains(source, destination):
    found = []
    for tn, (name, src, dest, fare) in trains.items():
        if src.lower() == source.lower() and dest.lower() == destination.lower():
            found.append((tn, name, fare))
    return found

def add_passenger(name, train_number, num_tickets):
    global pnr_counter
    if train_number not in trains:
        print("Invalid train number.")
        return None
    pnr_counter += 1
    train_name, src, dest, fare = trains[train_number]
    total_fare = fare * num_tickets
    booking = {
        "name": name,
        "train_number": train_number,
        "train_name": train_name,
        "source": src,
        "destination": dest,
        "tickets": num_tickets,
        "fare_per_ticket": fare,
        "total_fare": total_fare,
    }
    bookings[pnr_counter] = booking
    print(f"Booking successful! Your PNR is {pnr_counter}")
    return pnr_counter

def view_pnr_status(pnr):
    if pnr in bookings:
        b = bookings[pnr]
        print(f"\nPNR: {pnr}")
        print(f"Passenger Name: {b['name']}")
        print(f"Train: {b['train_name']} ({b['train_number']})")
        print(f"From: {b['source']} To: {b['destination']}")
        print(f"Tickets: {b['tickets']}")
        print(f"Fare per ticket: ₹{b['fare_per_ticket']}")
        print(f"Total fare: ₹{b['total_fare']}")
    else:
        print("Invalid PNR or booking not found.")

def display_all_bookings():
    if not bookings:
        print("No bookings found.")
        return
    print("\nAll Bookings:")
    grand_total = 0
    for pnr, b in bookings.items():
        print(f"PNR: {pnr} | Name: {b['name']} | Train: {b['train_name']} | Tickets: {b['tickets']} | Total Fare: ₹{b['total_fare']}")
        grand_total += b['total_fare']
    print(f"\nTotal fare collected for all bookings: ₹{grand_total}")

def railway_booking_system():
    print("Welcome to Railway Ticket Booking System")

    while True:
        print("\nMenu:")
        print("1. Search Trains")
        print("2. Book Ticket")
        print("3. View PNR Status")
        print("4. Display All Bookings")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            src = input("Enter source city: ")
            dest = input("Enter destination city: ")
            result = search_trains(src, dest)
            if result:
                print("Available trains:")
                for tn, name, fare in result:
                    print(f"Train Number: {tn}, Name: {name}, Fare: ₹{fare}")
            else:
                print("No trains found for this route.")

        elif choice == '2':
            name = input("Enter passenger name: ")
            train_no = int(input("Enter train number to book: "))
            tickets = int(input("Enter number of tickets: "))
            add_passenger(name, train_no, tickets)

        elif choice == '3':
            pnr = int(input("Enter your PNR number: "))
            view_pnr_status(pnr)

        elif choice == '4':
            display_all_bookings()

        elif choice == '5':
            print("Thank you for using the Railway Ticket Booking System.")
            break

        else:
            print("Invalid choice. Please try again.")

railway_booking_system()