import cv2
image = cv2.imread("Edge detection & thresholding/images.jpg", cv2.IMREAD_GRAYSCALE)

edged = cv2.Canny(image, 50, 150)

cv2.imshow("Original_Image", image)
cv2.imshow("Edged_Image", edged)

cv2.waitKey(0)
cv2.destroyAllWindows()