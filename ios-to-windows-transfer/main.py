import os
import shutil
import socket
from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from typing import List

app = FastAPI()

# Directorio donde se guardarán los archivos
UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # No necesita conectarse realmente
        s.connect(('8.8.8.8', 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

@app.get("/", response_class=HTMLResponse)
async def read_index():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):
    uploaded_files = []
    for file in files:
        # Guardar el archivo en la carpeta de uploads
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        
        # Evitar sobrescribir archivos existentes
        base, extension = os.path.splitext(file.filename)
        counter = 1
        new_file_path = file_path
        while os.path.exists(new_file_path):
            new_file_path = os.path.join(UPLOAD_DIR, f"{base}_{counter}{extension}")
            counter += 1
            
        with open(new_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        uploaded_files.append(os.path.basename(new_file_path))
    
    return {"message": "Archivos subidos con éxito", "files": uploaded_files}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
