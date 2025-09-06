"""import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# Initialize hand detector with detection confidence and max number of hands
detector = HandDetector(detectionCon=0.5, maxHands=2)

# Open video capture (1 = external camera, 0 would be built-in webcam)
cap = cv2.VideoCapture(0)

# Set camera width and height
cap.set(3, 600)
cap.set(4, 400)

# Infinite loop to continuously read frames from camera
while True:
    success, img = cap.read()         # Capture a frame from camera
    img = cv2.flip(img, 1)            # Flip the image horizontally (mirror view)

    # Detect hands in the frame
    hand, img = detector.findHands(img)

    # Check if at least one hand is detected and it is the left hand
    if hand and hand[0]["type"] == "Left":
        fingers = detector.fingersUp(hand[0])  # Get which fingers are up
        totalFingers = fingers.count(1)        # Count how many fingers are raised

        # Display finger count on the screen
        cv2.putText(img, f'Fingers: {totalFingers}', (50, 50), 
                    cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

        # If all 5 fingers are up → GAS
        if totalFingers == 5:
            cv2.putText(img, "GAS", (200, 100), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
            pyautogui.keyDown("right")
            pyautogui.keyUp("left")

        # If no fingers are up → BRAKE
        elif totalFingers == 0:
            cv2.putText(img, "BRAKE", (200, 100), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
            pyautogui.keyDown("left")
            pyautogui.keyUp("right")
    
    cv2.imshow('Camera Feed', img)

    # Wait for 1 ms, allows breaking loop with key press
    cv2.waitKey(1)
"""
"""
import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# Initialize hand detector
detector = HandDetector(detectionCon=0.5, maxHands=2)

# Open video capture (0 = built-in webcam, 1/2 if you have external cameras)
cap = cv2.VideoCapture(0)

# Set camera width and height
cap.set(3, 600)
cap.set(4, 400)

while True:
    success, img = cap.read()
    if not success:
        print("⚠️ Camera not accessible")
        continue

    img = cv2.flip(img, 1)

    # Detect hands in the frame
    hands, img = detector.findHands(img)

    if hands:   # If at least one hand is detected
        hand = hands[0]  # Take the first detected hand

        # ✅ Check if it's the left hand
        if hand["type"] == "Left":
            fingers = detector.fingersUp(hand)
            totalFingers = fingers.count(1)

            # Display finger count
            cv2.putText(img, f'Fingers: {totalFingers}', (50, 50),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

            # Gas condition
            if totalFingers == 5:
                cv2.putText(img, "GAS", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
                pyautogui.keyDown("right")
                pyautogui.keyUp("left")

            # Brake condition
            elif totalFingers == 0:
                cv2.putText(img, "BRAKE", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
                pyautogui.keyDown("left")
                pyautogui.keyUp("right")

        # ❌ If it's the right hand → show warning message
        elif hand["type"] == "Right":
            cv2.putText(img, "This will work with Left Hand!", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

    # Show camera feed
    cv2.imshow('Camera Feed', img)
    cv2.waitKey(1)"""
import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# ----------------------------------------------
# STEP 1: SETUP
# ----------------------------------------------

# Create a HandDetector object
# - detectionCon=0.5 → minimum confidence 50% for detecting a hand
# - maxHands=2 → can track up to 2 hands
detector = HandDetector(detectionCon=0.5, maxHands=2)

# Open webcam
# - 0 means default laptop camera
# - use 1 or 2 if you have external cameras connected
cap = cv2.VideoCapture(0)

# Set camera resolution
cap.set(3, 600)   # width = 600 pixels
cap.set(4, 400)   # height = 400 pixels


# ----------------------------------------------
# STEP 2: MAIN LOOP (runs continuously)
# ----------------------------------------------
while True:
    # Read a frame from the webcam
    success, img = cap.read()

    # If frame is not captured (camera problem), skip this loop
    if not success:
        print("⚠️ Camera not accessible")
        continue

    # Flip image horizontally so it feels like a mirror
    img = cv2.flip(img, 1)

    # Detect hands inside the frame
    # - 'hands' contains information about each detected hand
    # - 'img' is the same image but with annotations (like landmarks)
    hands, img = detector.findHands(img)

    # ------------------------------------------
    # STEP 3: CHECK IF ANY HAND IS DETECTED
    # ------------------------------------------
    if hands:
        # Take the first detected hand (if two hands are present, ignore the second)
        hand = hands[0]

        # --------------------------------------
        # STEP 4: CHECK HAND TYPE
        # --------------------------------------
        if hand["type"] == "Left":   # Only work with LEFT hand

            # Get a list showing which fingers are up (1 = up, 0 = down)
            # Example: [0, 1, 1, 0, 0] → index + middle fingers up
            fingers = detector.fingersUp(hand)

            # Count how many fingers are up
            totalFingers = fingers.count(1)

            # Show number of fingers on screen
            cv2.putText(img, f'Fingers: {totalFingers}', (50, 50),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)

            # --------------------------------------
            # STEP 5: GAME CONTROL BASED ON FINGERS
            # --------------------------------------

            # 🚗 GAS → if all 5 fingers are open
            if totalFingers == 5:
                cv2.putText(img, "GAS", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
                # Hold down RIGHT arrow key
                pyautogui.keyDown("right")
                # Make sure LEFT arrow is released
                pyautogui.keyUp("left")

            # 🛑 BRAKE → if no fingers are open
            elif totalFingers == 0:
                cv2.putText(img, "BRAKE", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
                # Hold down LEFT arrow key
                pyautogui.keyDown("left")
                # Make sure RIGHT arrow is released
                pyautogui.keyUp("right")

            # ⚖️ NEUTRAL → if 1 to 4 fingers are open
            else:
                cv2.putText(img, "NEUTRAL", (200, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 0), 4)
                # Release both keys so car does nothing
                pyautogui.keyUp("left")
                pyautogui.keyUp("right")

        # --------------------------------------
        # STEP 6: IF RIGHT HAND IS SHOWN
        # --------------------------------------
        elif hand["type"] == "Right":
            # Show warning message
            cv2.putText(img, "This will work with Left Hand!", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

    # ------------------------------------------
    # STEP 7: SHOW FINAL OUTPUT
    # ------------------------------------------
    cv2.imshow('Camera Feed', img)

    # Wait 1 ms before going to next frame
    # (keeps video running smoothly)
    cv2.waitKey(1)
