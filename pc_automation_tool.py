import os
import shutil

print("=== PC AUTOMATION TOOL ===")
def create_folder():
    name = input("Enter Filename :")
    try:
        os.mkdir(name)
        print("Folder created.")
    except FileExistsError:
        print("Folder already exists!")

def list_files():
    print("\n--- Files & Folders ---")
    for item in os.listdir():
        print(item)

def rename_file():
    old = input("Enter old file name: ")
    new = input("Enter new file name: ")
    try:
        os.rename(old, new)
        print("File renamed.")
    except FileNotFoundError:
        print("File not found!")


def delete_file():
    name = input("Enter file/folder name to delete: ")

    if not os.path.exists(name):
        print("File or Folder not found!")
        return

    if os.path.isfile(name):
        os.remove(name)
        print("File deleted.")

    elif os.path.isdir(name):
        try:
            os.rmdir(name)
            print("Empty folder deleted.")
        except OSError:
            confirm = input("Folder contains files. Delete everything? (y/n): ")
            if confirm.lower() == "y":
                shutil.rmtree(name)
                print("Folder and all its contents deleted.")
            else:
                print("Deletion cancelled.")


def organize_files():
    print("\nOrganizing files")
    extensions = {
        "Images": [".png", ".jpg", ".jpeg"],
        "Docs": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv"],
        "Music": [".mp3", ".wav"]
    }

    for folder in extensions:
        if not os.path.exists(folder):
            os.mkdir(folder)

    for file in os.listdir():
        name, ext = os.path.splitext(file)
        for folder, exts in extensions.items():
            if ext.lower() in exts:
                shutil.move(file, folder)
                print(f"Moved {file} → {folder}")

while True:
    print("\n1. Create Folder")
    print("2. List Files")
    print("3. Rename File")
    print("4. Delete File")
    print("5. Auto Organize Files")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_folder()
    elif choice == "2":
        list_files()
    elif choice == "3":
        rename_file()
    elif choice == "4":
        delete_file()
    elif choice == "5":
        organize_files()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")