from fastapi import APIRouter, Query
from schemas import Appointment
import crud
from database import appointments

router = APIRouter()

@router.post("/appointments")
def create_appointment(app: Appointment):
    return crud.book_appointment(app)

@router.get("/appointments")
def read_appointments():
    return crud.get_appointments()

# ✅ Update status
@router.put("/appointments/{id}")
def update_appointment(id: int, status: str):
    return crud.update_status(id, status)

# ✅ Search
@router.get("/appointments/search")
def search(date: str):
    return [a for a in appointments if a.date == date]

# ✅ Pagination
@router.get("/appointments/paginate")
def paginate(skip: int = 0, limit: int = 5):
    return appointments[skip: skip + limit]