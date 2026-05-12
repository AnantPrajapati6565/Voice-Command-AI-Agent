# commands/system_info.py
import psutil
import datetime

def get_cpu() -> str:
    cpu = psutil.cpu_percent(interval=1)
    return f"CPU usage is {cpu} percent"

def get_ram() -> str:
    ram = psutil.virtual_memory()
    used  = round(ram.used  / (1024**3), 1)
    total = round(ram.total / (1024**3), 1)
    return f"RAM usage is {ram.percent} percent. {used} GB used out of {total} GB"

def get_disk() -> str:
    disk  = psutil.disk_usage('C:/')
    free  = round(disk.free  / (1024**3), 1)
    total = round(disk.total / (1024**3), 1)
    return f"Disk is {disk.percent} percent full. {free} GB free out of {total} GB"

def get_battery() -> str:
    battery = psutil.sensors_battery()
    if battery is None:
        return "No battery detected. You are on a desktop PC."
    percent = round(battery.percent)
    plugged = "plugged in" if battery.power_plugged else "on battery power"
    return f"Battery is at {percent} percent and {plugged}"

def get_time() -> str:
    now = datetime.datetime.now()
    return f"Current time is {now.strftime('%I:%M %p')}"

def get_date() -> str:
    now = datetime.datetime.now()
    return f"Today is {now.strftime('%A, %B %d, %Y')}"

def get(info_type: str) -> str:
    info_type = info_type.lower().strip() if info_type else "time"
    handlers = {
        "cpu":      get_cpu,
        "processor":get_cpu,
        "ram":      get_ram,
        "memory":   get_ram,
        "disk":     get_disk,
        "storage":  get_disk,
        "battery":  get_battery,
        "time":     get_time,
        "date":     get_date,
    }
    fn = handlers.get(info_type)
    if fn:
        return fn()
    return f"I don't know how to get {info_type} info"