import cv2
import os
print(os.path.exists(r"D:\face_open_cv_python\video_capture_function\Saved picture.jpg"))

# # blurrred_image =cv2.GaussianBlur(image,(kernel_siize_x, kernal_size_y), sigma)
# image = cv2.imread("D:\face_open_cv_python\video_capture_function\ved picture.jpg")

# blurred = cv2.GaussianBlur(image, (7,7), 0)

# cv2.imshow("Original Image", image)
# cv2.imshow("Blurred Image", blurred)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

import os

folder = r"D:\face_open_cv_python\video_capture_function"
print("Files in folder:")
print(os.listdir(folder))
