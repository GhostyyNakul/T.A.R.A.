import subprocess
import json 
import os
import webbrowser
from urllib.parse import quote_plus
from command_parser import normalize_name
extensions = (".lnk", ".exe", ".appref-ms")

def find_app(app_name):

    app_name = app_name.lower().strip()

    search_locations = [
        os.path.join(
            os.environ["APPDATA"],
            "Microsoft", "Windows",
            "Start Menu", "Programs"
        ),
        os.path.join(
            os.environ["PROGRAMDATA"],
            "Microsoft", "Windows",
            "Start Menu", "Programs"
        ),
        os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        ),
        os.path.join(
            os.environ["WINDIR"],
            "System32"
        )
    ]

    # STEP 1: Search application files
    for location in search_locations:

        if not os.path.isdir(location):
            continue

        for root, dirs, files in os.walk(location):

            for file in files:

                if file.lower().endswith(extensions):

                    shortcut_name = file.lower()

                    for ext in extensions:
                        if shortcut_name.endswith(ext):
                            shortcut_name = shortcut_name[:-len(ext)]
                            break

                    if normalize_name(app_name) == normalize_name(shortcut_name):

                        shortcut_path = os.path.join(root, file)

                        print("Application found:", shortcut_path)

                        return shortcut_path

    # STEP 2: Search registered Windows applications
    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-StartApps | ConvertTo-Json"
            ],
            capture_output=True,
            text=True,
            check=True
        )

        apps = json.loads(result.stdout)

        if isinstance(apps, dict):
            apps = [apps]

        # Exact match first
        for app in apps:
            if normalize_name(app["Name"].lower()) == normalize_name(app_name):

                print("Registered app found:", app["AppID"])
                return app["AppID"]

        # Partial match second
        for app in apps:
            if normalize_name(app_name) in normalize_name(app["Name"]):

                print("Registered app found:", app["AppID"])
                return app["AppID"]

    except (subprocess.SubprocessError, ValueError, OSError) as e:
        print("Registered app search error:", e)

    print("Application not found:", app_name)
    return None

def launch_app(app_name):

    app_path = find_app(app_name)

    if app_path:
        if os.path.exists(app_path):
            os.startfile(app_path)
        else:
            subprocess.Popen([
                "explorer.exe",
                "shell:AppsFolder\\" + app_path
            ])

        print(f"Launch request sent for {app_name}")
        return 1
    else:
        return 0

def open_in_web(app_name):
    search_url = "https://www.google.com/search?q=" + quote_plus(app_name)
    webbrowser.open(search_url)
    print(f"Opened web search for {app_name}")
