import cv2

#1. Load image(OpenCV reads images in BGR format)
img = cv2.imread('sample.jpg')

#2. Convert image to grayscale (reduces data  3x)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#Resize to standard dimensions for AI
resized_img = cv2.resize(gray_img, (128, 128))

#Normalize pixel intensities to [0 to 1]
normalized_img = resized_img / 255.0