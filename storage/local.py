import os
from config import UPLOAD_FOLDER

def save_image(file):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)
    return path
