import os
import shutil
from datetime import datetime

def create_backup(source_folder, backup_root):
    try:
        if not os.path.isdir(source_folder):
            return False, "Source folder does not exist.", ""

        if not os.path.isdir(backup_root):
            os.makedirs(backup_root, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        backup_folder = os.path.join(backup_root, f"backup_{timestamp}")

        shutil.copytree(source_folder, backup_folder)
        return True, "Backup created successfully!", backup_folder

    except Exception as e:
        return False, f"Error: {e}", ""

def main():
    source = input("Enter source folder path: ")
    backup = input("Enter backup destination path: ")

    success, message, backup_folder = create_backup(source, backup)
    if success:
        print(message)
        print(f"Saved to: {backup_folder}")
    else:
        print(message)

if __name__ == "__main__":
    main()