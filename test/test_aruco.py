import cv2
import numpy as np

from apps.shared.detection.aruco import MarkerDetector

def draw(markers):
    """markers: lista de (id, x, lado)"""
    frame = np.full((480, 640), 255, dtype=np.uint8)
    dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    for marker_id, x, side in markers:
        frame[100:100 + side, x:x + side] = cv2.aruco.generateImageMarker(
            dictionary, marker_id, side
        )
    return frame


def test_no_marker_returns_none():
    assert MarkerDetector().detect(draw([])) is None


def test_returns_largest_marker():
    frame = draw([(3, 50, 100), (7, 300, 200)])

    assert MarkerDetector().detect(frame) == 7

def test_marker_zero_is_detected():
    assert MarkerDetector().detect(draw([(0, 100, 150)])) == 0