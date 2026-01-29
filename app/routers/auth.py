from fastapi import APIRouter, Depends
from app.schemas.user import Login
from app.core.security import verify_password, create_token 
from app.models.user import fake_user

router = APIRouter()

@router.post("/login")
def login(data: Login):
    if data.username != fake_user["username"]:
        return {"error":"Invalid1"}
    
    if not verify_password(data.password, fake_user["password"]):
        return {"error":"Verification Failed"}

    token = create_token({"sub": data.username})
    return {"access_token": token}
