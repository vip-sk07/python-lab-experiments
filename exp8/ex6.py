class NotificationSystem:
    # Simulated method overloading using parameters and *args
    def send_notification(self, *args):
        if len(args) == 2:
            # Assume (recipient, message) → Email notification
            recipient, message = args
            print(f"📧 Email sent to {recipient}: {message}")
        elif len(args) == 3:
            # Assume (recipient, message, channel) → specific channel (SMS)
            recipient, message, channel = args
            if channel.lower() == "sms":
                print(f"📱 SMS sent to {recipient}: {message}")
            elif channel.lower() == "email":
                print(f"📧 Email sent to {recipient}: {message}")
            else:
                print(f"⚠️ Unknown channel: {channel}")
        else:
            print("❌ Invalid input format!")


# --- Main Program ---
notifier = NotificationSystem()

while True:
    print("\n--- Notification System ---")
    print("1. Send Email")
    print("2. Send SMS")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        to = input("Enter recipient email: ")
        msg = input("Enter message: ")
        notifier.send_notification(to, msg)

    elif choice == '2':
        to = input("Enter recipient phone number: ")
        msg = input("Enter message: ")
        notifier.send_notification(to, msg, "sms")

    elif choice == '3':
        print("Exiting Notification System. Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please try again.")
