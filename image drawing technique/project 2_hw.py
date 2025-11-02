#user se file loaction pass karna hai pass karna ka mtlb hai ki apka file location ko input mei dijye after input mei dene ke bad apko 
# option dena hai, mtlb multiple option dena hai ki apko line draw karna hai , circle drw karna hai ,kya apko rectangle draw karna hai, 
# ya phir text drwa karna hai agr user bolta hai ki humko line draw karna ha to ap usee value lo x1y1, x2y2 ki kis point se kis point tak
#  line draw karna hai  ye input lene ke bad as a output ap image ko draw karwaiye and usko option puchiye ki kya apko iss file ko save 
# karna hai agr yes bolta hai to save kijye agr no bolta hai to mt kijye save simlar rectangle ke sath karna hai , cirle ke sath karna hai,
#  or text ke sath karna hai

import cv2

# Step 1: Take image path input
image_path = input("Enter image path: ")
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
    exit()

print("Image loaded successfully ✅")

# Step 2: Ask user for drawing option
print("\nChoose an option to draw:")
print("1. Line")
print("2. Rectangle")
print("3. Circle")
print("4. Text")

choice = int(input("Enter your choice (1-4): "))

# Step 3: Perform selected drawing
if choice == 1:
    print("\nYou selected Line Drawing")
    x1 = int(input("Enter x1: "))
    y1 = int(input("Enter y1: "))
    x2 = int(input("Enter x2: "))
    y2 = int(input("Enter y2: "))
    color = (255, 0, 0)
    thickness = 3
    cv2.line(image, (x1, y1), (x2, y2), color, thickness)

elif choice == 2:
    print("\nYou selected Rectangle Drawing")
    x1 = int(input("Enter top-left x: "))
    y1 = int(input("Enter top-left y: "))
    x2 = int(input("Enter bottom-right x: "))
    y2 = int(input("Enter bottom-right y: "))
    color = (0, 255, 0)
    thickness = 3
    cv2.rectangle(image, (x1, y1), (x2, y2), color, thickness)

elif choice == 3:
    print("\nYou selected Circle Drawing")
    x = int(input("Enter center x: "))
    y = int(input("Enter center y: "))
    r = int(input("Enter radius: "))
    color = (0, 0, 255)
    thickness = 3
    cv2.circle(image, (x, y), r, color, thickness)

elif choice == 4:
    print("\nYou selected Text Drawing")
    text = input("Enter text to display: ")
    x = int(input("Enter x position: "))
    y = int(input("Enter y position: "))
    color = (0, 255, 255)
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(image, text, (x, y), font, 1, color, 2, cv2.LINE_AA)

else:
    print("Invalid choice! Exiting...")
    exit()

# Step 4: Show image
cv2.imshow("Result", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Step 5: Ask if user wants to save
save = input("Do you want to save the image? (yes/no): ").lower()
if save == "yes":
    output_path = "output_image.jpg"
    cv2.imwrite(output_path, image)
    print(f"Image saved as {output_path}")
else:
    print("Image not saved.")

    

