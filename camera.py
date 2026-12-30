import cv2
import time
import mediapipe as mp

options = mp.tasks.vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
    num_hands=2,   # two hands now
)
detector = mp.tasks.vision.HandLandmarker.create_from_options(options)

def distance(a, b):
    return ((a.x - b.x)**2 + (a.y - b.y)**2) ** 0.5

def count_fingers(hand):
    count = 0
    for tip in [8, 12, 16, 20]:
        if hand[tip].y < hand[tip - 2].y:
            count += 1
    if distance(hand[4], hand[17]) > distance(hand[3], hand[17]):   # thumb
        count += 1
    return count

def write(frame, text, x, y):
    cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = detector.detect_for_video(image, int(time.monotonic() * 1000))

    h, w, _ = frame.shape
    numbers = []

    # Sort hands from left to right on screen
    for hand in sorted(result.hand_landmarks, key=lambda hand: hand[0].x):
        xs = [int(p.x * w) for p in hand]
        ys = [int(p.y * h) for p in hand]
        count = count_fingers(hand)
        numbers.append(count)

        # Box around the hand, with its number
        cv2.rectangle(frame, (min(xs) - 20, min(ys) - 20),
                      (max(xs) + 20, max(ys) + 20), (0, 255, 0), 2)
        write(frame, str(count), min(xs), min(ys) - 30)

    if len(numbers) == 2:
        a, b = numbers
        write(frame, f"{a} + {b} = {a + b}", 30, 50)
    else:
        write(frame, "Show 2 hands", 30, 50)

    cv2.imshow("My Camera", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
detector.close()