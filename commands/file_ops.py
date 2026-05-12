# commands/file_ops.py
import os
import shutil

def open_item(name: str) -> str:
    search_dirs = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Downloads"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/"),
    ]
    for directory in search_dirs:
        path = os.path.join(directory, name)
        if os.path.exists(path):
            os.startfile(path)
            return f"Opened {name}"
    return f"Could not find {name}"

def list_files(directory: str = ".") -> list:
    directory = directory.strip() if directory else "."
    directory = directory.replace("desktop",   os.path.expanduser("~/Desktop"))
    directory = directory.replace("downloads", os.path.expanduser("~/Downloads"))
    directory = directory.replace("documents", os.path.expanduser("~/Documents"))
    try:
        return os.listdir(os.path.expanduser(directory))
    except:
        return []

def delete_item(name: str) -> str:
    search_dirs = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Downloads"),
    ]
    for d in search_dirs:
        path = os.path.join(d, name)
        if os.path.exists(path):
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
            return f"Deleted {name}"
    return f"File {name} not found"

def create_file(name: str) -> str:
    path = os.path.join(os.path.expanduser("~/Desktop"), name)
    with open(path, 'w') as f:
        f.write("")
    return f"Created file {name} on your Desktop"