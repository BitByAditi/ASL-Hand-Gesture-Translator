import cv2
import mediapipe as mp
import time

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

cap = cv2.VideoCapture(0)

current_letter = ""
built_text = ""
last_add_time = time.time()

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb_frame)

    current_letter = ""

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            # A = fist ✊
            if (
                landmarks[8].y > landmarks[5].y and
                landmarks[12].y > landmarks[9].y and
                landmarks[16].y > landmarks[13].y and
                landmarks[20].y > landmarks[17].y
            ):
                current_letter = "A"

            # B = open palm ✋
            elif (
                landmarks[8].y < landmarks[6].y and
                landmarks[12].y < landmarks[10].y and
                landmarks[16].y < landmarks[14].y and
                landmarks[20].y < landmarks[18].y
            ):
                current_letter = "B"

            # C = thumbs up 👍
            elif (
                landmarks[4].y < landmarks[3].y and
                landmarks[8].y > landmarks[6].y
            ):
                current_letter = "C"

            # D = index finger ☝️
            elif (
                landmarks[8].y < landmarks[6].y and
                landmarks[12].y > landmarks[10].y and
                landmarks[16].y > landmarks[14].y and
                landmarks[20].y > landmarks[18].y
            ):
                current_letter = "D"

            # E = two fingers ✌️
            elif (
                landmarks[8].y < landmarks[6].y and
                landmarks[12].y < landmarks[10].y and
                landmarks[16].y > landmarks[14].y and
                landmarks[20].y > landmarks[18].y
            ):
                current_letter = "E"

            # F = three fingers 🤟 placeholder
            elif (
                landmarks[8].y < landmarks[6].y and
                landmarks[12].y < landmarks[10].y and
                landmarks[16].y < landmarks[14].y and
                landmarks[20].y > landmarks[18].y
            ):
                current_letter = "F"

    # Add every 1 sec
    if current_letter and time.time() - last_add_time > 1:
        built_text += current_letter
        last_add_time = time.time()

    cv2.putText(frame, f"Letter: {current_letter}", (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.putText(frame, f"Text: {built_text}", (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Alphabet Mode", frame)

    key = cv2.waitKey(1) & 0xFF

    # q = quit
    if key == ord('q'):
        break

    # space = add space
    elif key == ord('s'):
        built_text += " "

    # c = clear text
    elif key == ord('c'):
        built_text = ""

cap.release()
cv2.destroyAllWindows()