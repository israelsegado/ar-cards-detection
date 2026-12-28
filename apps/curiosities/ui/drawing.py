import cv2 as cv
import numpy as np


def draw_marker(frame, corners, color=(0, 255, 0), thickness=2):
    points = np.array(corners).reshape(-1, 2).astype(int)
    cv.polylines(frame, [points], True, color, thickness)


def overlay_panel(frame, panel):
    frame_h, frame_w = frame.shape[:2]
    panel_h, panel_w = panel.shape[:2]

    scale = min(frame_h / panel_h, frame_w / panel_w)
    new_w = int(panel_w * scale)
    new_h = int(panel_h * scale)
    resized = cv.resize(panel, (new_w, new_h))

    # pegado arriba a la derecha
    frame[:new_h, frame_w - new_w:] = resized