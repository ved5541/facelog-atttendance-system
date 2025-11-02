import cv2

image = cv2.imread("python_image.png") # to load image in progrrame


if image is None:
    print("Error: Image not found")
else:
    print("Image loaded successfully")

