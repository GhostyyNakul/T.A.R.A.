import webview
import json

window = webview.create_window(
    title="T.A.R.A.",
    url="http://localhost:5173",
    width=1200,
    height=800
)

def send_log(message):
    window.evaluate_js(
        f"window.addLog({json.dumps(message)})"
    )

def test():
    send_log("Heard: wake up tara")
    send_log("TARA: Welcome back sir.")
    send_log("Heard: hey tara")
    send_log("TARA: Yes sir.")

window.events.loaded += test

webview.start()