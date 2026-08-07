import cv2
import numpy as np

def get_color_name(h):
    if h < 10 or h > 170:
        return "Red"
    elif 35 < h < 85:
        return "Green"
    elif 100 < h < 130:
        return "Blue"
    else:
        return "Unknown"

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    
    height, width, _ = frame.shape
    center_x, center_y = width // 2, height // 2
    cv2.rectangle(frame, (center_x - 30, center_y - 30), (center_x + 30, center_y + 30), (255, 255, 255), 2)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    h, s, v = hsv[center_y, center_x]
    
    color_name = get_color_name(h)

    cv2.putText(frame, f"Color: {color_name}", (50, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 3)
    
    cv2.imshow("Color Identifier", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()