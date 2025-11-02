import cv2
import numpy as np
image = cv2.imread("video_capture_function/mount.jpg")   
if image is None:
    print("Could not load image")
else:
    (h, w)=image.shape[:2]
    center = (w//2, h//2)
    M = cv2.getRotationMatrix2D(center, 90, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h))

    sharpen_kernel = np.array(
        [[0, -1, 0],
         [-1, 5, -1],
         [0, -1, 0]]
    )
    sharpened = cv2.filter2D(rotated, -1, sharpen_kernel)
    cv2.imshow("Rotated 90 degree", rotated)
    cv2.imshow("Sharpened Image", sharpened)
    cv2.waitKey(0)
    cv2.destroyAllWindows()