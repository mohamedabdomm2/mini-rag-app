from enum import Enum

class ResponseSignal(Enum):
    FILE_VALIDATION_SUCCESS = "File validation successful."
    FILE_NOT_SUPPORTED = "File type not supported."
    FILE_TOO_LARGE = "File size exceeds the maximum allowed size."
    FILE_UPLOAD_SUCCESS = "File uploaded successfully."
    FILE_UPLOAD_FAILURE = "File upload failed."
    PROCESSING_SUCCESS = "proccessing success"
    PROCESSING_FAILED = "processing failed"