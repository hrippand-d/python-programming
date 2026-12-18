"""
This module contains the BookingSystem controller class, handling 
data management, lists, and file I/O operations.
"""
import os
from models import Appointment

class BookingSystem:
    """
    The main controller class that handles the list of appointments 
    and flat-file database operations.
    """
    
    def __init__(self):
        self.appointments = []
        self.filename = "appointments_data.txt"
        self.load_from_file()

    def add_appointment(self, student, tutor, subject, time):
        """Creates a new appointment and appends it to the memory list."""
        new_app = Appointment(student, tutor, subject, time)
        self.appointments.append(new_app)
        print(f"\n[Success] Appointment for {student} added successfully!")

    def view_appointments(self):
        """Iterates through and displays all current appointments using a loop."""
        if not self.appointments:
            print("\n[Info] There are currently no appointments booked.")
            return

        print("\n--- Current Appointments ---")
        for index, app in enumerate(self.appointments):
            print(f"[{index + 1}] {app.get_summary()}")
        print("----------------------------")

    def save_to_file(self):
        """Writes all appointments from memory to the CSV text file."""
        try:
            with open(self.filename, 'w') as file:
                for app in self.appointments:
                    file.write(app.to_csv_format())
            print(f"\n[System] Data successfully saved to {self.filename}.")
        except Exception as e:
            # Exception handling for unexpected write errors
            print(f"\n[Error] Could not save to file: {e}")

    def load_from_file(self):
        """Loads appointments from the text file into memory on startup."""
        try:
            with open(self.filename, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    # Strip newline characters and split by comma
                    data = line.strip().split(',')
                    if len(data) == 4:
                        # Recreate the Appointment object
                        loaded_app = Appointment(data[0], data[1], data[2], data[3])
                        self.appointments.append(loaded_app)
            print(f"[System] Loaded {len(self.appointments)} appointments from database.")
        except FileNotFoundError:
            # Proper error management for missing files
            print("[System] No existing database found. A new one will be created upon saving.")