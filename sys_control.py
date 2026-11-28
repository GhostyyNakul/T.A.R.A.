from pycaw.pycaw import AudioUtilities
import screen_brightness_control as sbc
import psutil
from datetime import datetime
import os
import pygetwindow as gw
import pyautogui as pg
from command_parser import normalize_name
#---------------------VOLUME---------------------

device = AudioUtilities.GetSpeakers()
volume = device.EndpointVolume
def get_vol():
    vol=round(volume.GetMasterVolumeLevelScalar()*100)
    return vol

def set_vol(vol):
    vol = max(0, min(vol, 100))
    volume.SetMasterVolumeLevelScalar(vol/100, None)

def inc_vol(amt):
    set_vol(get_vol()+amt)

def dec_vol(amt):
    set_vol(get_vol()-amt)

def mute():
    volume.SetMute(1, None)

def unmute():
    volume.SetMute(0, None)

def toggle_mute():
    if volume.GetMute():
        unmute()
    else:
        mute()

#---------------------BRIGHTNESS---------------------

def get_brightness():
    brightness = sbc.get_brightness()
    if isinstance(brightness, list):
        return brightness[0]
    return brightness

def set_brightness(value):
    value = max(0, min(value, 100))
    sbc.set_brightness(value)

def inc_brightness(amt):
    set_brightness(get_brightness()+amt)

def dec_brightness(amt):
    set_brightness(get_brightness()-amt)

#---------------------BATTERY---------------------

def get_battery():
    battery = psutil.sensors_battery()
    if battery is not None:
        return battery.percent
    else:
        return None

def charging_status():
    battery = psutil.sensors_battery()
    if battery is not None:
        return battery.power_plugged    
    else:
        return None

def battery_time():
    battery = psutil.sensors_battery()
    # Return remaining battery time
    if battery is not None and battery.secsleft >= 0:
        return ((battery.secsleft)/3600)  # Convert seconds to hours
    else:
        return None

#---------------------WINDOWS---------------------

def find_window(app_name):
    app_name = app_name.lower().strip()

    if not app_name:
        return None
    
    for window in gw.getAllWindows():
        if normalize_name(app_name) in normalize_name(window.title):
            return window

    return None

def min_wind(app_name):
    window = find_window(app_name)
    if window is not None:
        window.minimize()
        return True
    else:
        return False

def max_wind(app_name):
    window = find_window(app_name)
    if window is not None:
        window.maximize()
        return True
    else:
        return False

def restore_wind(app_name):
    window = find_window(app_name)
    if window is not None:
        window.restore()
        return True
    else:
        return False

def close_wind(app_name):
    window = find_window(app_name)
    if window is not None:
        window.close()
        return True
    else:
        return False

def switch_wind(app_name):
    window = find_window(app_name)

    if not window:
        return False

    try:
        if window.isMinimized:
            window.restore()

        window.activate()
        return True

    except gw.PyGetWindowException as e:
        print(f"Window activation failed: {e}")
        return False
def min_all_wind():
    pg.hotkey("win", "m")

#----------------SCREENSHOT---------------------

def ss():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    home = os.path.expanduser("~")
    filename = f"TARA_{timestamp}.png"
    folder = os.path.join(home, "Pictures", "TARA Screenshots")
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, filename)
    screenshot = pg.screenshot()
    screenshot.save(file_path)
    os.startfile(file_path)
    return file_path
