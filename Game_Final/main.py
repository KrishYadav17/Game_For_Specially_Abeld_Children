import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

detector = HandDetector(detectionCon=0.5, maxHands=2)
cap = cv2.VideoCapture(0)
cap.set(3, 600)
cap.set(4, 400)

while True:
    success, img = cap.read()
    if not success:
        print("⚠️ Camera not accessible")
        continue

    img = cv2.flip(img, 1)
    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]

        if hand["type"] == "Left":
            fingers = detector.fingersUp(hand)
            totalFingers = fingers.count(1)

            cv2.putText(img, f'Fingers: {totalFingers}', (50, 50),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

            if totalFingers == 5:
                cv2.putText(img, "GAS", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
                pyautogui.keyDown("right")
                pyautogui.keyUp("left")

            elif totalFingers == 0:
                cv2.putText(img, "BRAKE", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
                pyautogui.keyDown("left")
                pyautogui.keyUp("right")

            else:
                cv2.putText(img, "NEUTRAL", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 0), 4)
                pyautogui.keyUp("left")
                pyautogui.keyUp("right")

        elif hand["type"] == "Right":
            cv2.putText(img, "This will work with Left Hand!", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

    cv2.imshow('Camera Feed', img)
    cv2.waitKey(1)
