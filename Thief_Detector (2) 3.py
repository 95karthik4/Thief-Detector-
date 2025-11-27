import cv2
import time

print("Starting camera...")

cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

if not cap.isOpened():
    print("Webcam not available")
    exit()

time.sleep(1)

ok, ref_frame = cap.read()
if not ok:
    print("Could not read first frame")
    cap.release()
    exit()

ref_gray = cv2.cvtColor(ref_frame, cv2.COLOR_BGR2GRAY)
ref_gray = cv2.GaussianBlur(ref_gray, (21, 21), 0)

output_path = "/Users/karthik/Downloads/thief_detection_output.mp4"

h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, 20, (w, h))

if not out.isOpened():
    print("Could not create video file")
    cap.release()
    exit()

print("Recording... (press ESC to stop)")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    g = cv2.GaussianBlur(g, (21, 21), 0)

    diff = cv2.absdiff(ref_gray, g)
    th = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    th = cv2.dilate(th, None, 2)

    motion = False
    cnts, _ = cv2.findContours(th.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for c in cnts:
        if cv2.contourArea(c) < 700:
            continue
        x, y, w2, h2 = cv2.boundingRect(c)
        cv2.rectangle(frame, (x, y), (x + w2, y + h2), (0, 0, 255), 2)
        motion = True

    if motion:
        cv2.putText(frame, "UNSAFE", (w - 200, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3)

    out.write(frame)
    cv2.imshow("Thief Detector", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Saved video:", output_path)
