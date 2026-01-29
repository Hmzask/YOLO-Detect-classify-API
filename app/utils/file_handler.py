import shutil

def save(file):
    path = f"uploads/{file.filename}"
    with open(path,"wb") as f:
        shutil.copyfileobj(file.file,f)
    return path
