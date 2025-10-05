import cv2

# Define the coordinates for the rectangle (top-left and bottom-right corners)
start_point = (673,798)  # Top-left corner (x, y)
end_point = (713, 859)    # Bottom-right corner (x, y)

# Define the rectangle color in BGR (blue, green, red)
color = (0, 255, 0)  # Green color

# Define the thickness of the rectangle
thickness = 2
# Load an image (You can also capture a frame from a video)
image = cv2.imread("C:\Epic Games\A1.png")

# image =cv2.resize(image,(640,480))
# Draw the rectangle on the image
cv2.rectangle(image, start_point, end_point, color, thickness)

# Display the image with the rectangle
cv2.imshow('Image with Rectangle', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
