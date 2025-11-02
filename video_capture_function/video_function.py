import cv2

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read() # ret=True/false frame=image

    if not ret:
        print("Could not read freame")
        break
    
    if frame is None:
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
    cv2.imshow("Sharpened Image", sharpened)
    cv2.imshow("Webcam Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting.........")
        break

cap.release()
cv2.destroyAllWindows()