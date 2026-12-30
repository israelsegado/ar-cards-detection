import sys
from functools import cache

import cv2 as cv
import numpy as np

from apps.models3d.content.loader import ModelError, load_models
from apps.models3d.pose import marker_mvp
from apps.models3d.ui.renderer import Renderer
from apps.shared.detection.aruco import MarkerDetector
from apps.shared.detection.camera import Camera
from apps.shared.utils.paths import MODELS_DIR, MODELS_JSON

KEY_ESC = 27

@cache
def get_models():
    """Se cargan una sola vez, así volver a entrar es más rápido."""
    return load_models(MODELS_JSON, MODELS_DIR)

def overlay(frame, layer):
    alpha = layer[..., 3:] / 255.0
    mixed = frame * (1 - alpha) + layer[..., :3]
    return np.clip(mixed, 0, 255).astype(np.uint8)

def run(window) -> str:
    """Ejecuta la app y devuelve "menu" o "quit"."""
    detector = MarkerDetector()
    renderer = None
    uploaded = {}

    with Camera() as camera:
        try:
            while True:
                frame = camera.read()
                if frame is None:
                    return "menu"
                height, width = frame.shape[:2]

                if renderer is None:
                    loading = frame.copy()
                    cv.putText(loading, "Cargando...", (30, 50),
                               cv.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                    window.show(loading)
                    try:
                        models = get_models()
                    except ModelError as e:
                        print(e)
                        sys.exit(1)
                    renderer = Renderer((width, height))
                    uploaded = {i: renderer.upload(m.parts)
                                for i, m in models.items()}

                draws = []
                for marker_id, corners in detector.detect_all(frame):
                    if marker_id in uploaded:
                        mvp = marker_mvp(corners, width, height)
                        if mvp is not None:
                            draws.append((uploaded[marker_id], mvp))
                if draws:
                    frame = overlay(frame, renderer.render(draws))

                key = window.show(frame)
                if key == KEY_ESC:
                    return "menu"
                if key == ord("q") or not window.is_open():
                    return "quit"
        finally:
            if renderer is not None:
                renderer.ctx.release()