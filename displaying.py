import cv2


image = cv2.imread("python_image.png") # to load image in progrrame


if image is not None:
    cv2.imshow("Image showing", image)   #open the image window
    cv2.waitKey(0)  # ye 0 likhne ka mtln hai ki ye tab tak hatega nhi jatak koi button nhi click karenge or wait ka mtlb hai wait karna
    cv2.destroyAllWindows()  # ye window ko band karega
else:
    print("Could not load the image")

