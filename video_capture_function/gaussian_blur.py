import cv2

image = cv2.imread("video_capture_function/ved picture.jpg")
blurred = cv2.GaussianBlur(image, (3, 3), 4)
cv2.imshow("Original_Image", image)
cv2.imshow("Blurred_Image", blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()