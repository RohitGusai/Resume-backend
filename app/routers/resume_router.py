from fastapi import APIRouter, Depends, HTTPException, status, File, Form, UploadFile
from pydantic import BaseModel
from typing import Optional
from app.models.resume_model import ResumeSchema
from app.config.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
import os
import aiofiles


resume_router = APIRouter(prefix="/resume", tags=["Resume"])


class resume_out(BaseModel):
    msg: str
    error: Optional[str] = None


upload_dir = "Upload_Resume"

os.makedirs(upload_dir, exist_ok=True)


@resume_router.post("/upload")
async def resume_upload(
    user_id: int = Form(), file: UploadFile = File(), db: AsyncSession = Depends(get_db)
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invlaid file type. Only pdf file are allowed",
        )

    unique_filename = f"{file.user_id}{file.filename}"
    file_storage = os.path.join(upload_dir, unique_filename)

    try:
        async with aiofiles.open(file_storage, "wb") as out_file:
            while content := await file.read(1024 * 1024):  # Read 1MB chunks
                await out_file.write(content)
        db_resume = ResumeSchema(
            user_id=user_id,
            filename=file.filename,
            file_path=file_storage,
            status="Uploaded",
        )
        db.add(db_resume)
        await db.commit()
        await db.refresh(db_resume)

        return {
            "status": "success",
            "message": "Resume securely saved to local storage and recorded in DB.",
        }

    except Exception as e:
        await db.rollback()

        if os.path.exists(file_storage):
            os.remove(file_storage)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process upload{str(e)}",
        )

    # try:
    #     db_model = ResumeSchema(**resume.model_dump())
    #     db.add(db_model)
    #     await db.commit()
    #     await db.refresh(db_model)

    #     return resume_out(mas="Resume Upload Successfully")
    # except Exception as e:
    #     await db.rollback()
    #     raise HTTPException(
    #         detail=f"Database error: {str(e)}",
    #         status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #     )
