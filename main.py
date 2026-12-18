"""
The entry point of the application containing the interactive menu.
"""
from system import BookingSystem

def main():
    """
    The main menu loop serving as the user interactive component.
    Utilizes while loops and conditional statements.
    """
    print("=====================================")
    print(" Welcome to the ASC Booking System")
    print("=====================================")
    
    # Instantiate the system controller
    system = BookingSystem()

    # Infinite loop for the interactive menu
    while True:
        print("\n=== Main Menu ===")
        print("1. Add a new appointment")
        print("2. View all appointments")
        print("3. Save and Exit")
        
        choice = input("Enter your choice (1-3): ")

        # Conditional control structures for menu routing
        if choice == '1':
            try:
                student = input("Enter Student Name: ")
                tutor = input("Enter Tutor Name: ")
                subject = input("Enter Subject: ")
                time = input("Enter Time (e.g., 14:00): ")
                
                # Basic validation
                if student and tutor and subject and time:
                    system.add_appointment(student, tutor, subject, time)
                else:
                    print("\n[Error] All fields must be filled out.")
            except ValueError as e:
                # Catching unexpected input errors
                print(f"\n[Error] Invalid input detected: {e}")

        elif choice == '2':
            system.view_appointments()

        elif choice == '3':
            system.save_to_file()
            print("Exiting system. Goodbye!")
            break # Breaks the while loop to end the program

        else:
            print("\n[Error] Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()