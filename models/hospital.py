import csv
import os
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")

APPOINTMENT_FILE = os.path.join(DATA_DIR, "appointment.csv")
PATIENT_FILE = os.path.join(DATA_DIR, "patients.csv")
STAFF_FILE = os.path.join(DATA_DIR, "staff.csv")


class Hospital:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    # -------- Staff --------
    def add_staff(self, staff):
        """Add new staff member"""
        try:
            with open(STAFF_FILE, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    staff.id, staff.name, staff.get_role(),
                    staff.department, staff.salary
                ])
            return True
        except Exception as e:
            print(f"Error adding staff: {e}")
            return False

    def read_staff(self):
        """Read all staff members"""
        if not os.path.exists(STAFF_FILE):
            return []
        try:
            with open(STAFF_FILE, "r", encoding='utf-8') as f:
                reader = csv.reader(f)
                return [row for row in reader if row]
        except Exception as e:
            print(f"Error reading staff: {e}")
            return []

    def get_staff_by_id(self, staff_id):
        """Get staff information by ID"""
        staff_list = self.read_staff()
        for staff in staff_list:
            if staff[0] == staff_id:
                return staff
        return None

    def delete_staff(self, staff_id):
        """Delete staff by ID"""
        try:
            staff_list = self.read_staff()
            original_count = len(staff_list)
            
            # Filter out the staff to delete
            updated_staff = [staff for staff in staff_list if staff[0] != staff_id]
            
            # Check if staff was found
            if len(updated_staff) == original_count:
                return False  # Staff not found
            
            # Write back to file
            with open(STAFF_FILE, "w", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerows(updated_staff)
            
            return True
        except Exception as e:
            print(f"Error deleting staff: {e}")
            return False

    # -------- Patient --------
    def add_patient(self, patient):
        """Add new patient"""
        try:
            with open(PATIENT_FILE, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    patient.id, patient.name, patient.diagnosis
                ])
            return True
        except Exception as e:
            print(f"Error adding patient: {e}")
            return False

    def read_patients(self):
        """Read all patients"""
        if not os.path.exists(PATIENT_FILE):
            return []
        try:
            with open(PATIENT_FILE, "r", encoding='utf-8') as f:
                reader = csv.reader(f)
                return [row for row in reader if row]
        except Exception as e:
            print(f"Error reading patients: {e}")
            return []

    def get_patient_by_id(self, patient_id):
        """Get patient by ID"""
        patients = self.read_patients()
        for patient in patients:
            if patient[0] == patient_id:
                return patient
        return None

    # -------- Appointment --------
    def add_appointment(self, appointment):
        """Add new appointment"""
        try:
            with open(APPOINTMENT_FILE, "a", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    appointment.date,
                    appointment.time,
                    appointment.patient.id,
                    appointment.patient.name,
                    appointment.doctor.id,
                    appointment.doctor.name
                ])
            return True
        except Exception as e:
            print(f"Error adding appointment: {e}")
            return False

    def read_appointments(self):
        """Read all appointments"""
        if not os.path.exists(APPOINTMENT_FILE):
            return []
        try:
            with open(APPOINTMENT_FILE, "r", encoding='utf-8') as f:
                reader = csv.reader(f)
                appointments = []
                for row in reader:
                    if len(row) == 6:
                        appointments.append(row)
                return appointments
        except Exception as e:
            print(f"Error reading appointments: {e}")
            return []

    def delete_appointment(self, patient_id):
        """Delete appointment by patient ID"""
        try:
            appointments = self.read_appointments()
            original_count = len(appointments)
            
            # Keep appointments that don't match the patient_id
            updated = [a for a in appointments if a[2] != patient_id]
            
            # Check if any were removed
            if len(updated) == original_count:
                print(f"No appointments found for patient ID: {patient_id}")
                return False
            
            # Write back to file
            with open(APPOINTMENT_FILE, "w", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerows(updated)
            
            return True
        except Exception as e:
            print(f"Error deleting appointment: {e}")
            return False

    def get_today_appointments(self):
        """Get today's appointments"""
        appointments = self.read_appointments()
        today = datetime.now().strftime("%Y-%m-%d")
        return [app for app in appointments if app[0] == today]