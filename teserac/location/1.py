import pyautogui
import time

print("Move your mouse to the desired position. Press Ctrl+C to stop.")
# 390 477
# 1145 654


#673 798

#713 859
try:
    while True:
        # Get the current mouse position
        x, y = pyautogui.position()

        # Print the current mouse coordinates
        print(f"Mouse position: (x={x}, y={y})", end="\r")

        # Small delay to avoid overwhelming the output
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nProgram terminated.")
