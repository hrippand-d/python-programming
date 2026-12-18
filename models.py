"""
This module contains the data classes for the Booking System.
It complies with PEP 8 standards and features at least 4 classes.
"""

class Person:
    """Base class representing a generic person."""
    
    def __init__(self, first_name, last_name, id_number):
        self.first_name = first_name
        self.last_name = last_name
        self.id_number = id_number

    def get_full_name(self):
        """Returns the full name of the person."""
        return f"{self.first_name} {self.last_name}"

    def get_id(self):
        """Returns the ID number."""
        return self.id_number

    def to_csv_format(self):
        """Formats base person data for CSV storage."""
        return f"{self.first_name},{self.last_name},{self.id_number}"


class Student(Person):
    """Class representing a student, inheriting from Person."""
    
    def __init__(self, first_name, last_name, id_number, major):
        super().__init__(first_name, last_name, id_number)
        self.major = major

    def get_major(self):
        """Returns the student's major."""
        return self.major

    def set_major(self, new_major):
        """Updates the student's major."""
        self.major = new_major

    def to_csv_format(self):
        """Overrides base method to include major."""
        base_csv = super().to_csv_format()
        return f"{base_csv},{self.major}"


class Tutor(Person):
    """Class representing a tutor, inheriting from Person."""
    
    def __init__(self, first_name, last_name, id_number, subject_expertise):
        super().__init__(first_name, last_name, id_number)
        self.subject_expertise = subject_expertise

    def get_expertise(self):
        """Returns the tutor's area of expertise."""
        return self.subject_expertise

    def set_expertise(self, new_expertise):
        """Updates the tutor's expertise."""
        self.subject_expertise = new_expertise

    def to_csv_format(self):
        """Overrides base method to include expertise."""
        base_csv = super().to_csv_format()
        return f"{base_csv},{self.subject_expertise}"


class Appointment:
    """Class to represent a single tutoring appointment."""
    
    def __init__(self, student_name, tutor_name, subject, time_slot):
        self.student_name = student_name
        self.tutor_name = tutor_name
        self.subject = subject
        self.time_slot = time_slot

    def get_summary(self):
        """Returns a user-friendly string for the terminal view."""
        return f"{self.student_name} with {self.tutor_name} for {self.subject} at {self.time_slot}"

    def update_time(self, new_time):
        """Updates the time slot of the appointment."""
        self.time_slot = new_time

    def to_csv_format(self):
        """Formats the object data for saving to the text file."""
        return f"{self.student_name},{self.tutor_name},{self.subject},{self.time_slot}\n"