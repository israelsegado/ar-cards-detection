import cv2 as cv
import numpy as np

MARKER = np.array([[-.5, .5, 0], [.5, .5, 0],
                   [.5, -.5, 0], [-.5, -.5, 0]], np.float32)

def marker_mvp(corners, width, height, near=0.1, far=100.0):
    f = width 
    K = np.array([[f, 0, width / 2],
                  [0, f, height / 2],
                  [0, 0, 1]], np.float64)
    ok, rvec, tvec = cv.solvePnP(MARKER, corners.astype(np.float32), K,
                                 None, flags=cv.SOLVEPNP_IPPE_SQUARE)
    if not ok:
        return None

    pose = np.eye(4)
    pose[:3, :3] = cv.Rodrigues(rvec)[0]
    pose[:3, 3] = tvec.ravel()

    projection = np.array([
        [2 * f / width, 0, 0, 0],
        [0, -2 * f / height, 0, 0],
        [0, 0, (far + near) / (far - near), -2 * far * near / (far - near)],
        [0, 0, 1, 0]])
    return projection @ pose