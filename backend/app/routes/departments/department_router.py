from fastapi import APIRouter

department_router = APIRouter()


@department_router.get("/")
async def get_all_departments():
    return {"message": "hey mate"}
