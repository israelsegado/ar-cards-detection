from pathlib import Path
import cv2 as cv
import numpy as np

from apps.shared.utils.paths import ARUCO_MARKERS_DIR, SAMPLE_ARUCO_MARKERS_DIR

dictionary = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_100)

for marker_id in range(4):
    marker = cv.aruco.generateImageMarker(dictionary, marker_id, 400)
    card = np.pad(marker, 60, constant_values=255) 
    cv.imwrite(str(SAMPLE_ARUCO_MARKERS_DIR / f"marker_{marker_id}.png"), card)