from models.hospital import Hospital
from models.doctor import Doctor
from models.nurse import Nurse
from models.patient import Patient
from models.appointment import Appointment
from datetime import datetime

hospital = Hospital()

def validate_date(date_str):
    """Validate date format YYYY-MM-DD"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True, None
    except ValueError:
        return False, "Date must be in YYYY-MM-DD format"

def validate_time(time_str):
    """Validate time format HH:MM"""
    try:
        datetime.strptime(time_str, "%H:%M")
        return True, None
    except ValueError:
        return False, "Time must be in HH:MM format"

def validate_salary(salary_str):
    """Validate salary is positive number"""
    try:
        salary = float(salary_str)
        if salary <= 0:
            return False, "Salary must be greater than 0"
        return True, salary
    except ValueError:
        return False, "Salary must be a number"

def validate_id(id_str, id_type="Staff"):
    """Validate ID format"""
    if not id_str:
        return False, f"{id_type} ID cannot be empty"
    if len(id_str) < 3:
        return False, f"{id_type} ID must be at least 3 characters"
    return True, None

def get_numeric_input(prompt, min_val=1, max_val=1000000):
    """Get and validate numeric input"""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Value must be between {min_val} and {max_val}")
        except ValueError:
            print("Please enter a valid number")

while True:
    print("\n" + "="*40)
    print("      DIGITAL HOSPITAL SYSTEM")
    print("="*40)
    print("1. Add Staff")
    print("2. Add Patient")
    print("3. Create Appointment")
    print("4. Show All Appointments")
    print("5. Show All Staff")
    print("6. Delete Appointment")
    print("7. Check Staff Information")
    print("8. Delete Staff")
    print("9. Search Appointments")
    print("10. View All Patients")
    print("11. Search Patient by ID")
    print("0. Exit")
    print("-"*40)

    choice = input("Choose an option (0-11): ").strip()

    if choice == "1":
        print("\n--- ADD NEW STAFF ---")
        
        while True:
            role = input("Role (Doctor/Nurse): ").strip().lower()
            if role in ['doctor', 'nurse']:
                break
            print("Invalid role. Please enter 'Doctor' or 'Nurse'")
        
        while True:
            name = input("Full Name: ").strip()
            if name and len(name) >= 2:
                break
            print("Name must be at least 2 characters")
        
        while True:
            sid = input("Staff ID (e.g., D001, N001): ").strip()
            valid, error = validate_id(sid, "Staff")
            if valid:
                # Check if ID already exists
                existing = hospital.get_staff_by_id(sid)
                if existing:
                    print(f"Staff ID {sid} already exists! Try different ID.")
                    continue
                break
            print(error)
        
        salary = get_numeric_input("Monthly Salary: $")
        
        dept = input("Department: ").strip()
        if not dept:
            dept = "General"
        
        try:
            staff = Doctor(name, sid, salary, dept) if role == "doctor" else Nurse(name, sid, salary, dept)
            hospital.add_staff(staff)
            print(f"\n✓ {role.title()} '{name}' added successfully!")
            print(f"  ID: {sid}, Department: {dept}, Salary: ${salary}")
        except Exception as e:
            print(f"Error adding staff: {e}")

    elif choice == "2":
        print("\n--- ADD NEW PATIENT ---")
        
        while True:
            name = input("Patient Full Name: ").strip()
            if name and len(name) >= 2:
                break
            print("Name must be at least 2 characters")
        
        while True:
            pid = input("Patient ID (e.g., P001): ").strip()
            valid, error = validate_id(pid, "Patient")
            if valid:
                # Check if patient already exists
                patients = hospital.read_patients()
                existing = any(p[0] == pid for p in patients)
                if existing:
                    print(f"Patient ID {pid} already exists! Try different ID.")
                    continue
                break
            print(error)
        
        while True:
            diagnosis = input("Initial Diagnosis: ").strip()
            if diagnosis:
                break
            print("Diagnosis cannot be empty")
        
        try:
            patient = Patient(name, pid, diagnosis)
            hospital.add_patient(patient)
            print(f"\n✓ Patient '{name}' added successfully!")
            print(f"  ID: {pid}, Diagnosis: {diagnosis}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    elif choice == "3":
        print("\n--- CREATE NEW APPOINTMENT ---")
        
        # Validate and get date
        while True:
            date = input("Date (YYYY-MM-DD): ").strip()
            valid, error = validate_date(date)
            if valid:
                # Check if date is in future
                appt_date = datetime.strptime(date, "%Y-%m-%d").date()
                today = datetime.now().date()
                if appt_date < today:
                    print("Cannot book appointments in the past!")
                    continue
                break
            print(error)
        
        # Validate and get time
        while True:
            time = input("Time (HH:MM, 24-hour format): ").strip()
            valid, error = validate_time(time)
            if valid:
                # Check if time is reasonable (between 8 AM and 8 PM)
                hour = int(time.split(':')[0])
                if hour < 8 or hour > 20:
                    print("Appointments only available between 8:00 and 20:00")
                    continue
                break
            print(error)
        
        # Check patient
        while True:
            pid = input("Patient ID: ").strip()
            patients = hospital.read_patients()
            patient_info = None
            for p in patients:
                if p[0] == pid:
                    patient_info = p
                    break
            
            if patient_info:
                pname = patient_info[1]
                print(f"Patient found: {pname}")
                break
            else:
                print(f"No patient found with ID: {pid}")
                create_new = input("Create new patient? (yes/no): ").lower()
                if create_new == 'yes':
                    # Quick patient creation
                    name = input("Patient Name: ").strip()
                    diagnosis = input("Diagnosis: ").strip()
                    patient = Patient(name, pid, diagnosis)
                    hospital.add_patient(patient)
                    pname = name
                    print("Patient created successfully!")
                    break
                else:
                    continue
        
        # Check doctor
        while True:
            did = input("Doctor ID: ").strip()
            doctor_info = hospital.get_staff_by_id(did)
            
            if doctor_info:
                dname = doctor_info[1]
                role = doctor_info[2]
                if role.lower() != 'doctor':
                    print(f"ID {did} belongs to a {role}, not a Doctor!")
                    continue
                print(f"Doctor found: Dr. {dname}")
                break
            else:
                print(f"No doctor found with ID: {did}")
                view_all = input("View all doctors? (yes/no): ").lower()
                if view_all == 'yes':
                    staff = hospital.read_staff()
                    doctors = [s for s in staff if s[2].lower() == 'doctor']
                    if doctors:
                        print("\nAvailable Doctors:")
                        for d in doctors:
                            print(f"  ID: {d[0]}, Name: {d[1]}, Dept: {d[3]}")
                    else:
                        print("No doctors available!")
                continue
        
        try:
            patient = Patient(pname, pid, "Temporary")
            doctor = Doctor(dname, did, 0, "General")
            
            appt = Appointment(date, time, patient, doctor)
            hospital.add_appointment(appt)
            
            print(f"\n✓ Appointment created successfully!")
            print(f"  Date: {date}")
            print(f"  Time: {time}")
            print(f"  Patient: {pname} ({pid})")
            print(f"  Doctor: Dr. {dname} ({did})")
        except Exception as e:
            print(f"Error creating appointment: {e}")

    elif choice == "4":
        print("\n--- ALL APPOINTMENTS ---")
        apps = hospital.read_appointments()
        
        if not apps:
            print("No appointments found.")
        else:
            # Sort appointments by date and time
            apps.sort(key=lambda x: (x[0], x[1]))
            
            today = datetime.now().strftime("%Y-%m-%d")
            upcoming = []
            past = []
            
            for a in apps:
                if a[0] >= today:
                    upcoming.append(a)
                else:
                    past.append(a)
            
            if upcoming:
                print("\nUPCOMING APPOINTMENTS:")
                for i, a in enumerate(upcoming, 1):
                    status = "TODAY" if a[0] == today else ""
                    print(f"\n{i}. {status}")
                    print(f"   Date: {a[0]}")
                    print(f"   Time: {a[1]}")
                    print(f"   Patient: {a[3]} (ID: {a[2]})")
                    print(f"   Doctor: {a[5]} (ID: {a[4]})")
            
            if past:
                print(f"\nPAST APPOINTMENTS ({len(past)}):")
                show_past = input("Show past appointments? (yes/no): ").lower()
                if show_past == 'yes':
                    for i, a in enumerate(past, 1):
                        print(f"\n{i}. {a[0]} at {a[1]} - {a[3]} with Dr. {a[5]}")

    elif choice == "5":
        print("\n--- ALL STAFF ---")
        staff = hospital.read_staff()
        
        if not staff:
            print("No staff records found.")
        else:
            # Separate doctors and nurses
            doctors = [s for s in staff if s[2].lower() == 'doctor']
            nurses = [s for s in staff if s[2].lower() == 'nurse']
            others = [s for s in staff if s[2].lower() not in ['doctor', 'nurse']]
            
            total_salary = sum(float(s[4]) for s in staff)
            
            print(f"\nTotal Staff: {len(staff)}")
            print(f"Total Monthly Salary: ${total_salary:,.2f}")
            
            if doctors:
                print(f"\nDOCTORS ({len(doctors)}):")
                print("-" * 60)
                for d in doctors:
                    print(f"  ID: {d[0]:<6} | Dr. {d[1]:<15} | Dept: {d[3]:<12} | Salary: ${float(d[4]):,.2f}")
            
            if nurses:
                print(f"\nNURSES ({len(nurses)}):")
                print("-" * 60)
                for n in nurses:
                    print(f"  ID: {n[0]:<6} | Nurse {n[1]:<15} | Dept: {n[3]:<12} | Salary: ${float(n[4]):,.2f}")
            
            if others:
                print(f"\nOTHER STAFF ({len(others)}):")
                for o in others:
                    print(f"  ID: {o[0]} - {o[1]} ({o[2]})")

    elif choice == "6":
        print("\n--- DELETE APPOINTMENT ---")
        
        while True:
            pid = input("Enter Patient ID: ").strip()
            if pid:
                break
            print("Patient ID cannot be empty")
        
        # Get appointments for this patient
        apps = hospital.read_appointments()
        patient_apps = [a for a in apps if a[2] == pid]
        
        if not patient_apps:
            print(f"No appointments found for patient ID: {pid}")
        else:
            print(f"\nFound {len(patient_apps)} appointment(s) for patient {pid}:")
            for i, app in enumerate(patient_apps, 1):
                print(f"{i}. Date: {app[0]}, Time: {app[1]}, Doctor: {app[5]}")
            
            if len(patient_apps) > 1:
                choice = input("\nDelete all appointments or select one? (all/select): ").lower()
                if choice == 'select':
                    try:
                        num = int(input(f"Enter appointment number (1-{len(patient_apps)}): "))
                        if 1 <= num <= len(patient_apps):
                            # We need to implement selective deletion
                            print("Feature coming soon! For now, all appointments will be deleted.")
                    except ValueError:
                        print("Invalid number")
            
            confirm = input(f"\nAre you sure you want to delete appointment(s) for patient {pid}? (yes/no): ").lower()
            if confirm == 'yes':
                hospital.delete_appointment(pid)
                print(f"✓ Appointment(s) deleted for patient {pid}")
            else:
                print("Deletion cancelled.")

    elif choice == "7":
        print("\n--- CHECK STAFF INFORMATION ---")
        
        while True:
            sid = input("Enter Staff ID: ").strip()
            if sid:
                break
            print("Staff ID cannot be empty")
        
        staff_info = hospital.get_staff_by_id(sid)
        
        if staff_info:
            print(f"\n{'='*40}")
            print(f"STAFF DETAILS - ID: {sid}")
            print(f"{'='*40}")
            print(f"Name:        {staff_info[1]}")
            print(f"Role:        {staff_info[2]}")
            print(f"Department:  {staff_info[3]}")
            print(f"Salary:      ${float(staff_info[4]):,.2f}")
            
            # Get appointments for this staff
            apps = hospital.read_appointments()
            staff_apps = [a for a in apps if a[4] == sid]
            
            if staff_apps:
                print(f"\nUpcoming Appointments: {len(staff_apps)}")
                for app in staff_apps[:5]:  # Show first 5
                    print(f"  • {app[0]} {app[1]}: {app[3]} (Patient ID: {app[2]})")
                if len(staff_apps) > 5:
                    print(f"  ... and {len(staff_apps)-5} more")
        else:
            print(f"No staff found with ID: {sid}")
            similar = input("View all staff? (yes/no): ").lower()
            if similar == 'yes':
                staff = hospital.read_staff()
                if staff:
                    print("\nAll Staff IDs:")
                    for s in staff:
                        print(f"  {s[0]} - {s[1]} ({s[2]})")

    elif choice == "8":
        print("\n--- DELETE STAFF ---")
        
        while True:
            sid = input("Enter Staff ID to delete: ").strip()
            if sid:
                break
            print("Staff ID cannot be empty")
        
        staff_info = hospital.get_staff_by_id(sid)
        
        if not staff_info:
            print(f"No staff found with ID: {sid}")
        else:
            print(f"\nStaff to be deleted:")
            print(f"  Name: {staff_info[1]}")
            print(f"  Role: {staff_info[2]}")
            print(f"  Department: {staff_info[3]}")
            
            # Check if staff has appointments
            apps = hospital.read_appointments()
            staff_apps = [a for a in apps if a[4] == sid]
            
            if staff_apps:
                print(f"\n⚠ WARNING: This staff has {len(staff_apps)} upcoming appointment(s)!")
                print("You must reassign or cancel these appointments first.")
                show_apps = input("Show appointments? (yes/no): ").lower()
                if show_apps == 'yes':
                    for app in staff_apps:
                        print(f"  • {app[0]} {app[1]} with patient {app[3]} (ID: {app[2]})")
                print("Deletion cancelled.")
                continue
            
            # Confirm deletion
            confirm = input(f"\nAre you SURE you want to delete {staff_info[1]}? (yes/NO): ").lower()
            if confirm == 'yes':
                # Double confirmation
                final = input("Type 'DELETE' to confirm permanent deletion: ").upper()
                if final == 'DELETE':
                    success = hospital.delete_staff(sid)
                    if success:
                        print(f"✓ Staff '{staff_info[1]}' has been permanently deleted.")
                    else:
                        print(f"Failed to delete staff.")
                else:
                    print("Deletion cancelled.")
            else:
                print("Deletion cancelled.")

    elif choice == "9":
        print("\n--- SEARCH APPOINTMENTS ---")
        print("Search by:")
        print("1. Patient ID")
        print("2. Doctor ID")
        print("3. Date")
        
        search_choice = input("Choose search option (1-3): ").strip()
        apps = hospital.read_appointments()
        
        if not apps:
            print("No appointments found.")
        else:
            results = []
            if search_choice == "1":
                pid = input("Enter Patient ID: ").strip()
                results = [a for a in apps if a[2] == pid]
                if results:
                    print(f"\nAppointments for Patient ID {pid}:")
                else:
                    print(f"No appointments found for Patient ID {pid}")
            
            elif search_choice == "2":
                did = input("Enter Doctor ID: ").strip()
                results = [a for a in apps if a[4] == did]
                if results:
                    print(f"\nAppointments for Doctor ID {did}:")
                else:
                    print(f"No appointments found for Doctor ID {did}")
            
            elif search_choice == "3":
                date = input("Enter Date (YYYY-MM-DD): ").strip()
                results = [a for a in apps if a[0] == date]
                if results:
                    print(f"\nAppointments on {date}:")
                else:
                    print(f"No appointments found on {date}")
            
            else:
                print("Invalid search option")
                continue
            
            if results:
                results.sort(key=lambda x: x[1])  # Sort by time
                for i, r in enumerate(results, 1):
                    print(f"\n{i}. Time: {r[1]}")
                    print(f"   Patient: {r[3]} (ID: {r[2]})")
                    print(f"   Doctor: {r[5]} (ID: {r[4]})")

    elif choice == "10":
        print("\n--- ALL PATIENTS ---")
        patients = hospital.read_patients()
        
        if not patients:
            print("No patients found.")
        else:
            print(f"Total Patients: {len(patients)}")
            print("-" * 60)
            for p in patients:
                # Count appointments for this patient
                apps = hospital.read_appointments()
                app_count = len([a for a in apps if a[2] == p[0]])
                
                print(f"ID: {p[0]:<6} | Name: {p[1]:<15} | Diagnosis: {p[2]:<20} | Appointments: {app_count}")

    elif choice == "11":
        print("\n--- SEARCH PATIENT BY ID ---")
        
        pid = input("Enter Patient ID: ").strip()
        patients = hospital.read_patients()
        
        patient_found = None
        for p in patients:
            if p[0] == pid:
                patient_found = p
                break
        
        if patient_found:
            print(f"\nPatient Details:")
            print(f"  ID: {patient_found[0]}")
            print(f"  Name: {patient_found[1]}")
            print(f"  Diagnosis: {patient_found[2]}")
            
            # Get patient's appointments
            apps = hospital.read_appointments()
            patient_apps = [a for a in apps if a[2] == pid]
            
            if patient_apps:
                print(f"\nAppointment History ({len(patient_apps)}):")
                for app in patient_apps:
                    print(f"  • {app[0]} {app[1]} with Dr. {app[5]}")
        else:
            print(f"No patient found with ID: {pid}")

    elif choice == "0":
        print("\n" + "="*40)
        print("Thank you for using Digital Hospital System")
        print("Exiting...")
        print("="*40)
        break

    else:
        print("\nInvalid option! Please choose a number between 0-11.")
    
    # Pause before showing menu again
    if choice != "0":
        input("\nPress Enter to continue...")