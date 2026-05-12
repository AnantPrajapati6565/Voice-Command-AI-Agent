# commands/process_mgr.py
import psutil

def list_processes() -> list:
    procs = []
    for p in psutil.process_iter(['name', 'pid']):
        try:
            procs.append(p.info['name'])
        except:
            pass
    return procs[:10]

def kill(name: str) -> str:
    name = name.lower().strip()
    killed = 0
    for p in psutil.process_iter(['name', 'pid']):
        try:
            if name in p.info['name'].lower():
                p.kill()
                killed += 1
        except:
            pass
    if killed:
        return f"Stopped {killed} process called {name}"
    return f"No process named {name} was found"