# test_camera.py
import cv2

cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("✓ Camera opened successfully!")
    ret, frame = cap.read()
    if ret:
        cv2.imshow('Camera Test', frame)
        cv2.waitKey(3000)
else:
    print("✗ Camera failed to open")
    print("Trying camera index 1...")
    cap = cv2.VideoCapture(1)
    if cap.isOpened():
        print("✓ Camera 1 works!")
        
cap.release()
cv2.destroyAllWindows()