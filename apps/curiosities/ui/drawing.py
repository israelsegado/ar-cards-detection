import cv2 as cv
import numpy as np

def draw_marker(frame, corners, color=(0, 255, 0), thickness=2):
    points = np.array(corners).reshape(-1, 2).astype(int)
    cv.polylines(frame, [points], True, color, thickness)

def compose(frame, panel, size):
    width, height = size
    canvas = np.full((height, width, 3), (230, 244, 250), np.uint8)  # crema en BGR
    area = width - (panel.shape[1] if panel is not None else 0)

    scale = min(area / frame.shape[1], height / frame.shape[0])
    w, h = int(frame.shape[1] * scale), int(frame.shape[0] * scale)
    x, y = (area - w) // 2, (height - h) // 2
    canvas[y:y + h, x:x + w] = cv.resize(frame, (w, h))

    if panel is not None:
        canvas[:, area:] = panel
    return canvas