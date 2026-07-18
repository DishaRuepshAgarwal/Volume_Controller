import cv2
import mediapipe as mp
import math
import numpy as np

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL

from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


# -----------------------------
# Initialize Volume Controller
# -----------------------------
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_,
    CLSCTX_ALL,
    None
)

volume = cast(interface, POINTER(IAudioEndpointVolume))

volRange = volume.GetVolumeRange()

minVol = volRange[0]
maxVol = volRange[1]

# -----------------------------
# MediaPipe Hands
# -----------------------------
mpHands = mp.solutions.hands

hands = mpHands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mpDraw = mp.solutions.drawing_utils

# -----------------------------
# Webcam
# -----------------------------
cap = cv2.VideoCapture(0)

volBar = 400
volPer = 0

smooth_volume = 0

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        mpDraw.draw_landmarks(
            img,
            hand,
            mpHands.HAND_CONNECTIONS
        )

        h, w, c = img.shape

        landmarks = []

        for id, lm in enumerate(hand.landmark):
            cx = int(lm.x * w)
            cy = int(lm.y * h)
            landmarks.append((id, cx, cy))

        # Thumb Tip = 4
        # Index Tip = 8

        x1, y1 = landmarks[4][1], landmarks[4][2]
        x2, y2 = landmarks[8][1], landmarks[8][2]

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)

        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

        cv2.circle(img, (cx, cy), 8, (0, 255, 0), cv2.FILLED)

        # Euclidean Distance
        length = math.hypot(x2 - x1, y2 - y1)

        # Smooth mapping
        vol = np.interp(length, [30, 220], [minVol, maxVol])

        smooth_volume = 0.8 * smooth_volume + 0.2 * vol

        volume.SetMasterVolumeLevel(smooth_volume, None)

        volBar = np.interp(length, [30, 220], [400, 150])

        volPer = np.interp(length, [30, 220], [0, 100])

        # If fingers are very close
        if length < 30:
            cv2.circle(img, (cx, cy), 10, (0, 0, 255), cv2.FILLED)

        cv2.putText(
            img,
            f"Distance: {int(length)} px",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    # Volume Bar
    cv2.rectangle(img, (50, 150), (85, 400), (255, 0, 0), 3)

    cv2.rectangle(
        img,
        (50, int(volBar)),
        (85, 400),
        (255, 0, 0),
        cv2.FILLED
    )

    cv2.putText(
        img,
        f"{int(volPer)} %",
        (40, 430),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("Gesture Volume Controller", img)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()