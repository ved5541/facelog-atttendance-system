# import cv2

# image = cv2.imread("video_capture_function/mount.jpg")
# blurred = cv2.medianBlur(image, 11)
# width, height = 400, 200   # <-- yaha user ke values rakh do

# # Make windows resizable
# cv2.namedWindow("Original_Image", cv2.WINDOW_NORMAL)
# cv2.namedWindow("Edged_Image", cv2.WINDOW_NORMAL)
# cv2.imshow("Original_Image", image)
# cv2.imshow("Cleaned_Image", blurred)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



import cv2

# Read original image
image = cv2.imread("video_capture_function/mount.jpg")

# Processing (operation on original size)
blurred = cv2.medianBlur(image, 11)

# ✅ Resize only for display (window size controlled by user)
width, height = 600, 300   # <-- yaha user ke values rakh do
disp_image = cv2.resize(image, (width, height))
disp_blurred = cv2.resize(blurred, (width, height))

# Show images in smaller window
cv2.imshow("Original_Image", disp_image)
cv2.imshow("Cleaned_Image", disp_blurred)

cv2.waitKey(0)
cv2.destroyAllWindows()
