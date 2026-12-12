import speech_recognition as sr
import re
import winsound
import os
from piper import PiperVoice
import wave
from word2number import w2n
import webview
import sys_control as sc
from app_finder import launch_app, open_in_web
import command_parser as cp
import file_manager as fm

voice = PiperVoice.load("en_GB-alba-medium.onnx")

# ==============================
# CONFIGURATION
# ==============================
WAKE_PHRASE = ["wake up tara", "i am back", "wake up", "tara wake up", "tara i am back", "i am back tara", "wake up tara i am back", "wake up tara i am back now", "wake up tara i am back now please"]
COMMAND_WAKE_WORDS = ["tara","hey tara","ok tara"]
window_actions = {"minimize": sc.min_wind,"maximize": sc.max_wind,
                  "restore": sc.restore_wind,"close": sc.close_wind,
                  "switch": sc.switch_wind}
# ==============================
# INITIALIZE
# ==============================
recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
recognizer.energy_threshold = 300
recognizer.pause_threshold = 1.0
recognizer.phrase_threshold = 0.3
recognizer.non_speaking_duration = 0.5

# ==============================
# TEXT TO SPEECH
# ==============================
def speak(text):
    print(f"T.A.R.A: {text}")

    # Create a temporary audio file
    audio_path = "tara_response.wav"
    
    try:
        with wave.open(audio_path, "wb") as wav_file:
            voice.synthesize_wav(text, wav_file)
        winsound.PlaySound(audio_path,winsound.SND_FILENAME)

    finally:
        # Delete the temporary audio after playback
        if os.path.exists(audio_path):
            os.remove(audio_path)

# ==============================
# SPEECH RECOGNITION
# ==============================

def listen(timeout=5):

    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(
                source,
                timeout=timeout
            )

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        ).lower()

        print("Heard:", text)
        return text

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        return ""

    except sr.RequestError as e:
        print("Google recognition error:", e)
        return ""


def Extract_num(text):
    number = re.search(r'\d+', text)
    if number is not None:
        return int(number.group())

    try:
        return w2n.word_to_num(text.lower())
    except ValueError:
        return None


# ==============================
# WINDOW
# ==============================

webview.create_window(
    "T.A.R.A.",
    "https://www.google.com",
    width=1200,
    height=800
)

webview.start()


# ==============================
# MAIN PROGRAM
# ==============================

print("============================================")
print("        T.A.R.A. ONLINE 🤖")
print("============================================\n")

# -------------------------------
# STAGE 1
# Wait for "Wake up T.A.R.A."
# --------------------------------

print("\nT.A.R.A. is sleeping...")
print('Say Wake Phrase to activate.')

with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source)
    
while True:
    try:
        text = listen(timeout=None)
        if text.lower() in WAKE_PHRASE:
            speak("Welcome back sir.")
            break   
    except sr.UnknownValueError:
        pass

    except sr.RequestError as e:
        print("Speech recognition error:", e)
        break


# --------------------------------
# STAGE 2
# Wait for "T.A.R.A."
# --------------------------------

while True:

    print("\nT.A.R.A. is waiting...")

    text = listen()

    # --------------------------------
    # Activate command mode
    # --------------------------------

    if any(word in text for word in COMMAND_WAKE_WORDS):

        print("Listening for command...")

        speak("Yes sir.")

        command = listen()

        # ==============================
        # COMMANDS
        # ==============================

        
        command = cp.normalize_command(command)
        parts = command.split(maxsplit = 1)
        action = parts[0] if parts else ""

        if "open" in command:

            app_name = command.split("open", 1)[1].strip()

            unnecessary_phrases = ["for me","please","right now","if you can",
            "for me please","for me right now","for me if you can","please for me",
            "please right now","please if you can"]

            for phrase in unnecessary_phrases:
                if app_name.endswith(phrase):
                    app_name = app_name.removesuffix(phrase).strip()

            if not app_name:
                speak("Which application should I open, sir?")

            else:
                a = launch_app(app_name)
                if a==1:
                    speak(f"Opening {app_name}, sir.")
                else:
                    a=fm.find_item(app_name, "both")
                    if a:                
                        fm.display_item(a)
                        speak(f"Found {len(a)} result(s) for {app_name}, sir. Please choose the number of the item you want to open.")
                        choice = listen()
                        choice = Extract_num(choice)
                        if fm.open_item(a, choice):
                            speak(f"Opening {app_name}, sir. {choice}")
                        else:
                            speak("Invalid choice, sir.")
                    else:
                        speak(f"{app_name} not found on the PC, sir. Opening it on the web")
                        open_in_web(app_name)
                                   
        elif "volume" in command:
            amt = Extract_num(command)

            if "increase" in command:
                if amt is not None:
                    sc.inc_vol(amt)
                    speak(f"Volume increased by {amt} percent, sir.")
                else: 
                    sc.inc_vol(10) 
                    speak(f"Volume increased by default percentage, sir.")  # Default increase by 10%

            elif "decrease" in command:
                if amt is not None:
                    sc.dec_vol(amt)
                    speak(f"Volume decreased by {amt} percent, sir.")
                else:
                    sc.dec_vol(10)  # Default decrease by 10%
                    speak(f"Volume decreased by default percentage, sir.")  # Default decrease by 10%

            elif "set" in command:
                if amt is not None:
                    sc.set_vol(amt)
                    speak(f"Volume set to {amt} percent, sir.")
                else:
                    speak("Please specify the volume level, sir.")

            elif "unmute" in command:
                sc.unmute()
                speak("Unmuted, sir.")

            elif "mute" in command:
                sc.mute()
                speak("Muted, sir.")

            elif "current" in command or "get" in command:
                current_volume = sc.get_vol()
                speak(f"The current volume is {current_volume} percent, sir.")

        elif "brightness" in command:
            amt = Extract_num(command)

            if "increase" in command:
                if amt is not None:
                    sc.inc_brightness(amt)
                    speak(f"Brightness increased by {amt} percent, sir.")
                else: 
                    sc.inc_brightness(10)
                    speak(f"Brightness increased by default percentage, sir.")  # Default increase by 10%

            elif "decrease" in command:
                if amt is not None:
                    sc.dec_brightness(amt)
                    speak(f"Brightness decreased by {amt} percent, sir.")
                else:
                    sc.dec_brightness(10)
                    speak(f"Brightness decreased by default percentage, sir.")  # Default decrease by 10%

            elif "set" in command:
                if amt is not None:
                    sc.set_brightness(amt)
                    speak(f"Brightness set to {amt} percent, sir.")
                else:
                    speak("Please specify the brightness level, sir.")

            elif "current" in command or "get" in command:
                current_brightness = sc.get_brightness()
                speak(f"The current brightness is {current_brightness} percent, sir.")

        elif "battery" in command:
            battery_percentage = sc.get_battery()
            charging = sc.charging_status()
            battery_time = sc.battery_time()
            if battery_percentage is not None:
                if charging:
                    speak(f"The battery is currently at {battery_percentage} percent and charging, sir.")
                else:
                    if battery_time is not None:
                        speak(f"The battery is currently at {battery_percentage} percent and not charging, remaining time is {battery_time:.2f} hours, sir.")
                    else:
                        speak(f"The battery is currently at {battery_percentage} percent and not charging, sir.")
            else:
                speak("Battery information is not available, sir.")

        elif "minimize all windows" in command:
            sc.min_all_wind()
            speak("Minimize all windows requested, sir.")

        elif action in window_actions:
            if len(parts)>1:
                app_name = parts[1]

                if action == "switch":
                    app_name = app_name.removeprefix("to ").strip()

                result = window_actions[action](app_name)
                if result:
                    speak("Done sir.")
                else:
                    speak(f"Could not find the window for {app_name}, sir.")

            else:
                speak("Please specify the application name for the window action, sir.")

        elif "screenshot" in command:
            screenshot_path = sc.ss()
            speak("Screenshot taken and saved, sir.")
        elif "exit" in command or "quit" in command or "goodbye" in command:
            speak("Goodbye sir.")
            break

        elif command:
            speak("I'm sorry sir. The command was not clear.")