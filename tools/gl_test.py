import cv2
import numpy as np

from apps.models3d.content.loader import load_models
from apps.models3d.ui.renderer import Renderer
from apps.shared.utils.paths import MODELS_DIR, MODELS_JSON

model = load_models(MODELS_JSON, MODELS_DIR)[0]
renderer = Renderer((800, 600))
print(renderer.ctx.info["GL_RENDERER"])

view = np.array([[1.1, 0,    0,     0],
                 [0,   0.7,  1.2,  -0.45],
                 [0,   0.6, -0.35,  0],
                 [0,   0,    0,     1]])
image = renderer.render([(renderer.upload(model.parts), view)])
cv2.imshow("test", image[..., :3])
cv2.waitKey(0)