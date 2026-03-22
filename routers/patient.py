from fastapi import APIRouter
from schemas import Patient
import crud

router = APIRouter()

@router.post("/patients")
def create_patient(patient: Patient):
    return crud.add_patient(patient)

@router.get("/patients")
def read_patients():
    return crud.get_patients()

@router.delete("/patients/{pid}")
def delete_patient(pid: int):
    return crud.delete_patient(pid)