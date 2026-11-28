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