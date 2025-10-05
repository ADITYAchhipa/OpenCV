from PIL import Image
import pytesseract
import pyautogui
import keyboard  # To capture keyboard events

# Set the path to tesseract executable
pytesseract.pytesseract.tesseract_cmd = r'tesseract.exe'

# Define the region to capture (x, y, width, height)
# Example: (left, top, width, height)
region = (673 ,798,40 ,62)  # Modify this with your desired region

print("Press 'Esc' to stop reading the screen...")
flag=True
try:
    while True:
    
        if not flag:
            # Capture the specific region of the screen
            screenshot = pyautogui.screenshot(region=region)

           # Perform OCR on the image
            text = pytesseract.image_to_string(screenshot)

            # Print the extracted text
            print(text)

            # Break the loop if 'Esc' key is pressed
            if keyboard.is_pressed('esc'):
                print("Stopping screen capture...")
                break

except KeyboardInterrupt:
    print("Program interrupted and terminated.")
