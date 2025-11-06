import cv2
import numpy as np

cap = cv2.VideoCapture(0)


if not cap.isOpened():
    print('camera not found')
    exit()


print('motion detector')
print(' [s] - skrin')
print(' [r] - sbros')
print(' [q] - exit')

ret, frame1 = cap.read()
ret, frame2 = cap.read()

sensitivity = 30
min_area = 500

while True:
    diff = cv2.absdiff(frame1, frame2)

    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)

    blue = cv2.GaussianBlur(gray, (5, 5), 0)

    _, thresh = cv2.threshold(blue, sensitivity, 255, cv2.THRESH_BINARY)

    dilated = cv2.dilate(thresh, None, iterations=3)

    contours, _ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    display_frame = frame1.copy()

    motion_detected = False

    for contour in contours:
        area = cv2.contourArea(contour)

        if area < min_area:
            continue

        motion_detected = True

        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(display_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.putText(display_frame, f'help: {int(area)}', (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    status = 'object detection !' if motion_detected else 'not detection'
    color = (0, 0, 255) if motion_detected else (0, 255, 0)

    cv2.putText(display_frame, status, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.putText(display_frame, f'sensitivity: {sensitivity}', (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

    cv2.imshow('detection motion', display_frame)
    cv2.imshow('threshold', thresh)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        print('exit work')
        break
    elif key == ord('s'):
        filename = f'motion_{cv2.getTickCount()}.jpg'
        cv2.imwrite(filename, display_frame)
        print(f'save photo: {filename}')
    elif key == ord('r'):
        print('zbros cadr')
        ret, frame1 = cap.read()
        ret, frame2 = cap.read()
        continue
    elif key == ord('+') or key == ord('='):
        sensitivity = min(sensitivity + 5, 100)
        print(f'choc: {sensitivity}')
    elif key == ord('-'):
        sensitivity = max(sensitivity - 5, 5)
        print(f'choc: {sensitivity}')

    frame1 = frame2
    ret, frame2 = cap.read()

    if not ret:
        print('error cadr')
        break

cap.release()
cv2.destroyAllWindows()










