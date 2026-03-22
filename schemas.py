from pydantic import BaseModel

class Patient(BaseModel):
    id: int
    name: str
    age: int
    gender: str

class Doctor(BaseModel):
    id: int
    name: str
    specialization: str
    available: bool = True

class Appointment(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    date: str
    status: str = "Booked"