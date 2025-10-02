import cv2
import mediapipe as mp
import numpy as np
import time
import pytesseract
import re
import pyttsx3  # 🔊 Added for voice output

# Set Tesseract OCR path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):  # 🔊 Voice function
    engine.say(text)
    engine.runAndWait()

# Initialize MediaPipe Hand Tracking
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.5)

# Create a blank canvas for drawing
canvas = np.zeros((480, 640, 3), dtype=np.uint8)

# Open the Webcam
cap = cv2.VideoCapture(0)

# Variables to store previous finger position, color, and pause state
prev_x, prev_y = None, None
draw_color = (255, 255, 255)  # White for better contrast
is_paused = False

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Flip the image horizontally for a mirror effect
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hand tracking
    result = hands.process(rgb_frame)

    # Check if a hand is detected
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            landmarks = hand_landmarks.landmark

            # Get Index Finger Tip (Landmark 8)
            h, w, c = frame.shape
            x, y = int(landmarks[8].x * w), int(landmarks[8].y * h)

            # Draw a small circle on the index finger tip
            cv2.circle(frame, (x, y), 10, draw_color, -1)

            # Detect gestures
            fingers = [landmarks[i].y < landmarks[i - 2].y for i in [8, 12, 16, 20]]

            if all(fingers):  # All fingers up → Erase
                cv2.putText(frame, "Erasing...", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                canvas = np.zeros((480, 640, 3), dtype=np.uint8)
            elif fingers[:2] == [True, True]:  # Index + Middle finger up → Pause
                is_paused = True
                cv2.putText(frame, "Paused", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
            else:
                is_paused = False

            # Draw on the canvas if not paused
            if not is_paused and prev_x is not None and prev_y is not None:
                cv2.line(canvas, (prev_x, prev_y), (x, y), draw_color, 10)  # Thicker strokes

            prev_x, prev_y = x, y

    # Merge canvas with webcam feed
    combined = cv2.addWeighted(frame, 0.7, canvas, 0.3, 0)

    # Show the output
    cv2.imshow("Air Writing - Improved OCR", combined)

    # Key press events
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):  # Save the drawing when 's' is pressed
        filename = f"drawing_{int(time.time())}.png"
        cv2.imwrite(filename, canvas)
        print(f"Drawing saved as {filename}")
    elif key == ord('r'):  # Recognize text when 'r' is pressed
        gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
        _, binary_canvas = cv2.threshold(gray_canvas, 100, 255, cv2.THRESH_BINARY_INV)

        recognized_text = pytesseract.image_to_string(binary_canvas, config="--psm 6")
        recognized_text = re.sub(r'[^A-Za-z0-9 ]', '', recognized_text)
        recognized_text = recognized_text.strip()

        print("Recognized Text:", recognized_text)

        if recognized_text:
            speak(f"Recognized text is {recognized_text}")  # 🔊 Speak it out
        else:
            speak("No recognizable text found")  # 🔊 Fallback voice
