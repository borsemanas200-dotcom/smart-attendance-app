import os
import time

db_path = os.path.join("backend", "attendance.db")
success_file = "db_deleted.txt"

print(f"Attempting to delete {db_path}...")

if os.path.exists(db_path):
    try:
        os.remove(db_path)
        print("Deleted.")
    except Exception as e:
        print(f"Error: {e}")
        with open("db_error.txt", "w") as f:
            f.write(str(e))
else:
    print("File not found.")

# Write success file
with open(success_file, "w") as f:
    f.write("DB Deleted Sequence Complete")
