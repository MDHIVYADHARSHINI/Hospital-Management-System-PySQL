import sqlite3

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('hospital_management.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS Patients (
    PatientID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Age INTEGER NOT NULL,
    Gender TEXT NOT NULL,
    Address TEXT,
    Phone TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Doctors (
    DoctorID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Specialty TEXT NOT NULL,
    Phone TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Appointments (
    AppointmentID INTEGER PRIMARY KEY AUTOINCREMENT,
    PatientID INTEGER NOT NULL,
    DoctorID INTEGER NOT NULL,
    Date TEXT NOT NULL,
    Time TEXT NOT NULL,
    FOREIGN KEY (PatientID) REFERENCES Patients(PatientID),
    FOREIGN KEY (DoctorID) REFERENCES Doctors(DoctorID)
)
''')

conn.commit()

# Functions for hospital management
def add_patient(name, age, gender, address, phone):
    cursor.execute('''
    INSERT INTO Patients (Name, Age, Gender, Address, Phone)
    VALUES (?, ?, ?, ?, ?)
    ''', (name, age, gender, address, phone))
    conn.commit()
    print("Patient added successfully.")

def add_doctor(name, specialty, phone):
    cursor.execute('''
    INSERT INTO Doctors (Name, Specialty, Phone)
    VALUES (?, ?, ?)
    ''', (name, specialty, phone))
    conn.commit()
    print("Doctor added successfully.")

def schedule_appointment(patient_id, doctor_id, date, time):
    cursor.execute('''
    INSERT INTO Appointments (PatientID, DoctorID, Date, Time)
    VALUES (?, ?, ?, ?)
    ''', (patient_id, doctor_id, date, time))
    conn.commit()
    print("Appointment scheduled successfully.")

def view_patients():
    cursor.execute('SELECT * FROM Patients')
    for row in cursor.fetchall():
        print(row)

def view_doctors():
    cursor.execute('SELECT * FROM Doctors')
    for row in cursor.fetchall():
        print(row)

def view_appointments():
    cursor.execute('SELECT * FROM Appointments')
    for row in cursor.fetchall():
        print(row)

def delete_patient(patient_id):
                cursor.execute('''
                DELETE FROM Patients WHERE PatientID = ?
                ''', (patient_id,))
                conn.commit()
                print("Patient deleted successfully.")

def delete_doctor(doctor_id):
                cursor.execute('''
                DELETE FROM Doctors WHERE DoctorID = ?
                ''', (doctor_id,))
                conn.commit()
                print("Doctor deleted successfully.")

def delete_appointment(appointment_id):
                cursor.execute('''
                DELETE FROM Appointments WHERE AppointmentID = ?
                ''', (appointment_id,))
                conn.commit()
                print("Appointment deleted successfully.")




if __name__ == "__main__":
    while True:
        print("\nHospital Management System")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Schedule Appointment")
        print("4. View Patients")
        print("5. View Doctors")
        print("6. View Appointments")
        print("7. Exit")
        print("8. Delete Patient")
        print("9. Delete Doctor")   
        print("10. Delete Appointment")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            name = input("Enter patient name: ")
            age = int(input("Enter patient age: "))
            gender = input("Enter patient gender: ")
            address = input("Enter patient address: ")
            phone = input("Enter patient phone: ")
            add_patient(name, age, gender, address, phone)
        elif choice == '2':
            name = input("Enter doctor name: ")
            specialty = input("Enter doctor specialty: ")
            phone = input("Enter doctor phone: ")
            add_doctor(name, specialty, phone)
        elif choice == '3':
            patient_id = int(input("Enter patient ID: "))
            doctor_id = int(input("Enter doctor ID: "))
            date = input("Enter appointment date (YYYY-MM-DD): ")
            time = input("Enter appointment time (HH:MM): ")
            schedule_appointment(patient_id, doctor_id, date, time)
        elif choice == '4':
            view_patients()
        elif choice == '5':
            view_doctors()
        elif choice == '6':
            view_appointments()
        elif choice == '7':
            print("Exiting...")
            break
        elif choice == '8':
            patient_id = int(input("Enter patient ID to delete: "))
            delete_patient(patient_id)  
            print("Patient deleted successfully.")  
        elif choice == '9':
            doctor_id = int(input("Enter doctor ID to delete: "))   
            delete_doctor(doctor_id)
            print("Doctor deleted successfully.")
        elif choice == '10':
            appointment_id = int(input("Enter appointment ID to delete: ")) 
            delete_appointment(appointment_id)
            print("Appointment deleted successfully.")      
        else:
            print("Invalid choice. Please try again.")

# Close the connection
conn.close()
