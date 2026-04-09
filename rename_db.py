import os
import time

old_name = os.path.join("backend", "attendance.db")
new_name = os.path.join("backend", f"attendance_{int(time.time())}.db.bak")

try:
    if os.path.exists(old_name):
        os.rename(old_name, new_name)
        print(f"Renamed to {new_name}")
    else:
        print("File not found")
except Exception as e:
    print(f"Error: {e}")
