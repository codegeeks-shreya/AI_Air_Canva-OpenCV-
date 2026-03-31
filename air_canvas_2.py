import cv2
import numpy as np
import mediapipe as mp
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

canvas = None
draw_color = (255, 0, 0)  # Default BLUE

xp, yp = 0, 0
mode = "STOP"

selected_x1, selected_x2 = 0, 100
last_select_time = 0

# List of colors.
colors = [(255,0,0),(0,255,0),(0,0,255),(0,0,0)]

print("✅ Air Canvas PRO Running | Press Q to Quit | Press C to Clear")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    if canvas is None:
        canvas = np.zeros((h, w, 3), dtype=np.uint8)


    for i, col in enumerate(colors):
        cv2.rectangle(frame, (i*100, 0), ((i+1)*100, 80), col, -1)

    cv2.putText(frame, "ERASER", (305, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)

    cv2.rectangle(frame, (selected_x1, 0), (selected_x2, 80), (255,255,255), 3)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        handLms = result.multi_hand_landmarks[0]

        lmList = []
        for lm in handLms.landmark:
            lmList.append((int(lm.x*w), int(lm.y*h)))

        x1, y1 = lmList[8]


        index_up = lmList[8][1] < lmList[6][1]
        middle_up = lmList[12][1] < lmList[10][1]

        # ✌️ Select
        if index_up and middle_up:
            mode = "SELECT"
            xp, yp = 0, 0

            if y1 < 80 and time.time() - last_select_time > 1:
                section = x1 // 100
                draw_color = colors[min(section,3)]
                selected_x1 = section * 100
                selected_x2 = (section + 1) * 100
                last_select_time = time.time()

        # ☝️ Draw
        elif index_up and not middle_up:
            mode = "DRAW"

            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            thickness = 40 if draw_color == (0,0,0) else 5
            cv2.line(canvas, (xp, yp), (x1, y1), draw_color, thickness)

            xp, yp = x1, y1

        # ✊ Stop
        else:
            mode = "STOP"
            xp, yp = 0, 0

        cv2.circle(frame, (x1, y1), 10, draw_color, -1)
        mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    else:
        mode = "STOP"
        xp, yp = 0, 0

    # Merging canvas
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, inv)
    frame = cv2.bitwise_or(frame, canvas)

    cv2.putText(frame, f"MODE: {mode}", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 3)


    tool = "DRAW"
    if draw_color == (0,0,0):
        tool = "ERASER"

    color_name = ""
    if draw_color == (255,0,0):
        color_name = "BLUE"
    elif draw_color == (0,255,0):
        color_name = "GREEN"
    elif draw_color == (0,0,255):
        color_name = "RED"

    cv2.putText(frame, f"TOOL: {tool}", (20, 170),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 3)


    if tool == "DRAW":
        cv2.putText(frame, f"COLOR: {color_name}", (20, 220),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 3)

    cv2.putText(frame, "Index Finger = DRAW", (20, h-80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.putText(frame, "Index + Middle = SELECT COLOR", (20, h-50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.putText(frame, "Close Hand = STOP", (20, h-20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.imshow("AI Air Canvas PRO", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
    elif key == ord('c'):
        canvas = np.zeros((h, w, 3), dtype=np.uint8)

cap.release()
cv2.destroyAllWindows()