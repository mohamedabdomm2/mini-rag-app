from .BaseController import BaseController
from models import ResponseSignal

from fastapi import UploadFile
class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def validate_uploaded_file(self, file: UploadFile):

        if file.content_type not in self.app_settings.FILE_ALLOWED_EXTENSIONS:
            return False, ResponseSignal.FILE_NOt_SUPPORTED.value

        if file.size > self.app_settings.FILE_MAX_SIZE:
            return False, ResponseSignal.FILE_TOO_LARGE.value
        return True, ResponseSignal.FILE_ValidaTION_SUCCESS.value
    
    
        