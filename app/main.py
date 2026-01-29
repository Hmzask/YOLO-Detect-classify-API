from fastapi import FastAPI
from app.routers import auth, ai

app = FastAPI()

app.include_router(auth.router, prefix="/auth")
app.include_router(ai.router, prefix="/ai")
