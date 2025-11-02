import cv2

#user input work


Image = input("put your image: ")
print("Hello,", Image)

image = cv2.imread(Image) # to load image in progrrame

if image is None:
    print("Error: Image not found")
else:
    print("Image loaded successfully")



    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    print("Image is converted")
    cv2.imshow("Grayscale Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


    choice = input("Do you want to display the image? (yes/no): ").strip().lower()

    if choice == "yes":
        cv2.imshow("Loaded Image", gray)
        cv2.waitKey(0)   # Wait until a key is pressed
        cv2.destroyAllWindows()
    else:
        print("Okay, image will not be displayed.")

    success = cv2.imwrite("output_python.png", image) # to save image in local file
    if success:
        
        saved_gray = cv2.imread("output_python.png", cv2.IMREAD_GRAYSCALE)
        cv2.imshow("Grayscale Image (after saving)", saved_gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        print("Image saved succesfully as 'output_python.png'")
    else:
        print("Failed to save an image")
    

    
