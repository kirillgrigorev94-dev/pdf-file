import os
import time
from django.conf import settings

def get_pdf_save_path():
    timestamp = int(time.time())
    folder_name = str(timestamp)
    folder_path = os.path.join(settings.PDF_ROOT, folder_name)
    
    os.makedirs(folder_path, exist_ok=True)
    
    file_name = f"invoice_{timestamp}.pdf"
    file_path = os.path.join(folder_path, file_name)
    
    return file_path, folder_path, timestamp