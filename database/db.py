# database/db.py
from pymongo import MongoClient
from datetime import datetime
import os

# ── Connect to MongoDB ─────────────────────────
try:
    client = MongoClient("mongodb://localhost:27017/",
                         serverSelectionTimeoutMS=3000)
    client.server_info()  # Test connection
    db            = client["voice_os_db"]
    commands_col  = db["commands"]
    sessions_col  = db["sessions"]
    users_col     = db["users"]
    print("[DB] MongoDB connected successfully")
    DB_AVAILABLE  = True
except Exception as e:
    print(f"[DB] MongoDB not available: {e}")
    DB_AVAILABLE  = False


# ── Session tracking ───────────────────────────
_current_session_id = None

def start_session(user="default"):
    """Call this when Voice OS starts."""
    global _current_session_id
    if not DB_AVAILABLE:
        return None
    session = {
        "user":       user,
        "started_at": datetime.now(),
        "ended_at":   None,
        "total_cmds": 0,
    }
    result = sessions_col.insert_one(session)
    _current_session_id = result.inserted_id
    print(f"[DB] Session started: {_current_session_id}")
    return _current_session_id

def end_session():
    """Call this when Voice OS shuts down."""
    if not DB_AVAILABLE or not _current_session_id:
        return
    sessions_col.update_one(
        {"_id": _current_session_id},
        {"$set": {"ended_at": datetime.now()}}
    )
    print("[DB] Session ended and saved.")


# ── Save every command ─────────────────────────
def save_command(command, intent, response, success=True):
    """Save one voice command to MongoDB."""
    if not DB_AVAILABLE:
        return
    record = {
        "session_id": _current_session_id,
        "command":    command,
        "intent":     intent,
        "response":   response,
        "success":    success,
        "timestamp":  datetime.now(),
    }
    commands_col.insert_one(record)


# ── Analytics ──────────────────────────────────
def get_total_commands():
    """Total number of commands ever given."""
    if not DB_AVAILABLE:
        return 0
    return commands_col.count_documents({})

def get_top_commands(limit=5):
    """Most frequently used commands."""
    if not DB_AVAILABLE:
        return []
    pipeline = [
        {"$group": {"_id": "$intent", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": limit}
    ]
    return list(commands_col.aggregate(pipeline))

def get_total_sessions():
    """Total number of sessions."""
    if not DB_AVAILABLE:
        return 0
    return sessions_col.count_documents({})

def get_recent_commands(limit=10):
    """Last N commands given."""
    if not DB_AVAILABLE:
        return []
    return list(commands_col.find(
        {},
        {"_id": 0, "command": 1, "intent": 1, "timestamp": 1}
    ).sort("timestamp", -1).limit(limit))

def get_success_rate():
    """Percentage of successful commands."""
    if not DB_AVAILABLE:
        return 0
    total   = commands_col.count_documents({})
    success = commands_col.count_documents({"success": True})
    if total == 0:
        return 0
    return round((success / total) * 100, 1)

def get_stats_summary():
    """All stats in one call for the GUI."""
    return {
        "total_commands": get_total_commands(),
        "total_sessions": get_total_sessions(),
        "success_rate":   get_success_rate(),
        "top_commands":   get_top_commands(5),
        "recent":         get_recent_commands(5),
    }


# ── Test if run directly ───────────────────────
if __name__ == "__main__":
    print("\n--- MongoDB Test ---")
    start_session("test_user")
    save_command("open notepad", "launch_app",  "Opening notepad",        True)
    save_command("cpu usage",    "system_cpu",  "CPU usage is 45 percent", True)
    save_command("random words", "unknown",     "Did not understand",      False)
    end_session()

    print(f"Total commands : {get_total_commands()}")
    print(f"Total sessions : {get_total_sessions()}")
    print(f"Success rate   : {get_success_rate()}%")
    print(f"Top commands   : {get_top_commands()}")
    print(f"Recent         : {get_recent_commands(3)}")
    print("--- Test Done ---")