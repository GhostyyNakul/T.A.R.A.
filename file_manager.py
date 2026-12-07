import os
from unittest import result
from command_parser import normalize_name
import re
home = os.path.expanduser("~")

search_locations = [
    os.path.join(home, "Desktop"),
    os.path.join(home, "Documents"),
    os.path.join(home, "Downloads"),
    os.path.join(home, "Pictures"),
    os.path.join(home, "Videos"),
    os.path.join(home, "Music")
]

def find_item(item_name, item_type):
    matches = []
    item_name = normalize_name(item_name).lower().strip()

    if not item_name:
        return matches

    if item_type not in ("file", "folder","both"):
        return matches

    for location in search_locations:
        for root, dirs, files in os.walk(location):
            items = {"file": files,"folder": dirs,"both": files + dirs}
            for item in items[item_type]:
                name = item.lower().replace("_", " ").replace("-", " ")
                if re.search(r"\b" + re.escape(item_name) + r"\b", name):
                     matches.append(os.path.join(root, item))

    return matches

results = find_item("logo","both")

def display_item(results):
    if not results:
        print("No results found.")
        return

    print(f"Found {len(results)} result(s):")
    for i, item in enumerate(results, start=1):
        print(f"{i}. {os.path.basename(item)}")
        print(f"   Location: {os.path.dirname(item)}\n")

def open_item(results, choice):
    if not results:
        print("No related results")
        return False
    elif choice < 1 or choice > len(results):
        print("Invalid choice.")
        return False
    
    path = results[choice - 1]
    try:
        os.startfile(path)
        return True
    except OSError as e:
        print(f"Error opening {path}: {e}")
        return False

def create_folder(folder_name, location):
    folder_name = folder_name.strip()
    invalid_chars = '<>:"/\\|?*'

    if not folder_name or any(char in folder_name for char in invalid_chars):
        print("Invalid folder name.")
        return False

    if not os.path.isdir(location):
        print(f"Invalid location: {location}")
        return False

    folder_path = os.path.join(location, folder_name)

    if os.path.exists(folder_path):
        print(f"An item named '{folder_name}' already exists.")
        return False

    try:
        os.mkdir(folder_path)
        print(f"Folder '{folder_name}' created in {location}.")
        return True

    except OSError as e:
        print(f"Error creating folder: {e}")
        return False

def create_file(file_name, location):
    file_name = file_name.strip()
    invalid_chars = '<>:"/\\|?*'

    if not file_name or any(char in file_name for char in invalid_chars):
        print("Invalid file name.")
        return False

    if not os.path.isdir(location):
        print(f"Invalid location: {location}")
        return False

    file_path = os.path.join(location, file_name)

    try:
        with open(file_path, "x"):
            pass
            return True
        
    except FileExistsError:
        print("File already exists.")
        return False
    
    except OSError as e:
        print(e)
        return False

def rename_item(old_path, new_name):
    new_name = new_name.strip()
    invalid_chars = '<>:"/\\|?*'
    
    if not new_name or any(char in new_name for char in invalid_chars):
        print("Invalid file name.")
        return False
    if os.path.exists(old_path):
        try:
            location = os.path.dirname(old_path)
            if os.path.isfile(old_path):
                old_extension = os.path.splitext(old_path)[1]
                new_extension = os.path.splitext(new_name)[1]
                if not new_extension:
                    new_name += old_extension
            new_path = os.path.join(location, new_name)
            os.rename(old_path, new_path)
            print(f"Renamed '{old_path}' to '{new_path}'.N")
            return True
        except OSError as e:
            print(e)
            return False    
    else:
        print(f"Item '{old_path}' does not exist.")
        return False