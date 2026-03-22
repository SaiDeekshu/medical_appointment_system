from fastapi import APIRouter
from schemas import Doctor
import crud

router = APIRouter()

@router.post("/doctors")
def create_doctor(doctor: Doctor):
    return crud.add_doctor(doctor)

@router.get("/doctors")
def read_doctors():
    return crud.get_doctors()