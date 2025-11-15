import pyautogui
import time

# Optional: list of car brands (currently not used)
data_car = ['BMW', 'Audi', 'Benz', 'BMW']
print("Car list:", data_car)

print("Auto-clicker started. Press Ctrl+C to stop.")

try:
    while True:
        pyautogui.click()       # Simulate a mouse click at current cursor position
        print("Clicked! Waiting 5 minutes...")
        time.sleep(300)         # Wait 300 seconds = 5 minutes
except KeyboardInterrupt:
    print("Auto-clicker stopped manually.")
