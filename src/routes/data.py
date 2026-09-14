from fastapi import FastAPI, APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
import aiofiles
from helpers.config import get_settings, Settings
from controllers import DataController, ProjectController
from models import ResponseSignal

data_router = APIRouter(
    prefix="/data_prefix",
    tags=["data_tag"]
    )
@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile,
                       app_settings: Settings = Depends(get_settings)):
    
    # validate the uploaded file
    is_valid, message = DataController().validate_uploaded_file(file)

    if not is_valid:
        return JSONResponse(
            status_code= status.HTTP_400_BAD_REQUEST,
            content={"message": message}
        )
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path = os.path.join(project_dir_path, file.filename)

    async with aiofiles.open(file_path, 'wb') as f:
        while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):  # Read the file in chunks
            await f.write(chunk)

    return JSONResponse(
    content={
        "signal": ResponseSignal.FILE_UPLOAD_SUCCESS.value
    }
)