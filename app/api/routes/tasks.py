from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def tasks_root():
    return {"message": "tasks route ok"}

