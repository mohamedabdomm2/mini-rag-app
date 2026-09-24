import os
from .BaseController import BaseController
from .ProjectController import ProjectController
from models import ResponseSignal

from fastapi import UploadFile
class DataController(BaseController):
    def __init__(self):
        super().__init__()

    def validate_uploaded_file(self, file: UploadFile):

        if file.content_type not in self.app_settings.FILE_ALLOWED_EXTENSIONS:
            return False, ResponseSignal.FILE_NOT_SUPPORTED.value

        if file.size > self.app_settings.FILE_MAX_SIZE:
            return False, ResponseSignal.FILE_TOO_LARGE.value
        
        return True, ResponseSignal.FILE_VALIDATION_SUCCESS.value

    def generate_unique_filepath(self, orig_file_name: str, project_id:str):
        random_key = self.generate_random_string()  
        project_path = ProjectController().get_project_path(project_id=project_id)
        clean_filename = self.get_clean_filename(orig_file_name)
        new_file_path = os.path.join(project_path, 
                                     random_key + "_" + clean_filename)

        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(project_path, 
                                         random_key + "_" + clean_filename)
        
        return new_file_path, random_key + "_" + clean_filename

    def get_clean_filename(self, orig_file_name: str):
        # Remove any unwanted characters from the original filename
        clean_filename = "".join(c for c in orig_file_name if c.isalnum() or c in (' ', '.', '_')).rstrip()

        return clean_filename
        