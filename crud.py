from database import patients, doctors, appointments

# ---------------- PATIENT ----------------
def add_patient(patient):
    patients.append(patient)
    return patient

def get_patients():
    return patients

def delete_patient(pid):
    for p in patients:
        if p.id == pid:
            patients.remove(p)
            return {"message": "Patient deleted"}
    return {"error": "Patient not found"}

# ---------------- DOCTOR ----------------
def add_doctor(doctor):
    doctors.append(doctor)
    return doctor

def get_doctors():
    return doctors

# ---------------- APPOINTMENT ----------------
def book_appointment(app):
    # check doctor exists
    doctor_exists = any(d.id == app.doctor_id for d in doctors)
    if not doctor_exists:
        return {"error": "Doctor not found"}

    appointments.append(app)
    return app

def get_appointments():
    return appointments

def update_status(app_id, status):
    for a in appointments:
        if a.id == app_id:
            a.status = status
            return a
    return {"error": "Appointment not found"}