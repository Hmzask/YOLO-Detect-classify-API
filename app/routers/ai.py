from fastapi import APIRouter, UploadFile
from app.services.yolo_service import detect, classify
from app.utils.file_handler import save
from fastapi.concurrency import run_in_threadpool

router = APIRouter()

@router.post("/detect")
async def detection(file: UploadFile):
    path = save(file)
    result = await run_in_threadpool(detect, path)
    return {"result": result}

@router.post("/classify")
async def classification(file: UploadFile):
    path = save(file)
    result = await run_in_threadpool(classify, path)
    return {"classification result": result}


