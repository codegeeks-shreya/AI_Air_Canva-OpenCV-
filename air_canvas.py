# import cv2
#
# for i in range(5):
#     cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
#     if cap.isOpened():
#         print(f"✅ Camera found at index {i}")
#         cap.release()
#     else:
#         print(f"❌ No camera at index {i}")


import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera is not opening ❌.")
    exit()

print("Camera has started successfully ✅.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("❌ Failed to capture frame")
        break

    # Flip mirror
    frame = cv2.flip(frame, 1)

    cv2.imshow("AI Air Canvas Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()