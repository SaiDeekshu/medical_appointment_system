from fastapi import FastAPI
from routers import patient, doctor, appointment

app = FastAPI(title="Medical Appointment System")

app.include_router(patient.router)
app.include_router(doctor.router)
app.include_router(appointment.router)

@app.get("/")
def home():
    return {"message": "Medical Appointment System API is running"}