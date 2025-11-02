import cv2

# Step 1: Take image path input
image_path = input("Enter image path: ")
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
    exit()

print("Image loaded successfully ✅")

# Step 2: Read instructions from file
file_name = input("Enter instruction file (e.g., input.txt): ")

try:
    with open(file_name, "r") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("Error: Instruction file not found!")
    exit()

# Step 3: Process each line from file
for line in lines:
    parts = line.strip().split()
    if not parts:
        continue
    
    shape = parts[0].lower()

    if shape == "line":
        x1, y1, x2, y2 = map(int, parts[1:])
        cv2.line(image, (x1, y1), (x2, y2), (255, 0, 0), 3)

    elif shape == "rectangle":
        x1, y1, x2, y2 = map(int, parts[1:])
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 3)

    elif shape == "circle":
        x, y, r = map(int, parts[1:])
        cv2.circle(image, (x, y), r, (0, 0, 255), 3)

    elif shape == "text":
        text = parts[1]
        x, y = map(int, parts[2:])
        cv2.putText(image, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 
                    1, (0, 255, 255), 2, cv2.LINE_AA)

    else:
        print(f"Unknown shape: {shape}")

# Step 4: Show result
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
