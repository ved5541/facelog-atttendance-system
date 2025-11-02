import cv2


image = cv2.imread("python_image.png") # to load image in progrrame


if image is not None:
    success = cv2.imwrite("output_python.png", image) # to save image in
    if success:
        print("Image saved succesfully as 'output_python.png'")
    else:
        print("Failed to save an image")
else:
    print("Error: Could not load image")