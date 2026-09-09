from fastapi import FastAPI, APIRouter, Depends
import os
from helpers.config import get_settings, Settings

base_router = APIRouter(
    prefix="/base_prefix",
    tags=["base_tag"]
)

@base_router.get("/")
async def welcome_message(app_settings: Settings = Depends(get_settings)):

    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION

    return {"message": f"Welcome and hi, {app_name} v{app_version}"}
