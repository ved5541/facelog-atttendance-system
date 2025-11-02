import cv2

image = cv2.imread("image handling/python_image.png")


if image is None:
    print("Image is not working")
else:
    print("Image is loaded succesfully!")

    cv2.putText(image, "Hello ved how are you, doing well",(50,300),cv2.FONT_HERSHEY_COMPLEX, 1.2, (255, 0, 0 ), 2)

    
         
    cv2.imshow("rectangle Drawing", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()