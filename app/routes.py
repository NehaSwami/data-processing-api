from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
from app.services import process_data

router = APIRouter()

UPLOAD_DIR = "data"

@router.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return {"message": "File Uploaded Successfully", "file_path": file_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/process/")
async def process(file_name: str):
    try:
        file_path = os.path.join(UPLOAD_DIR, file_name)

        df = process_data(file_path)

        return df.head(10).to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))