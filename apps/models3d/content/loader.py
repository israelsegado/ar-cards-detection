import json
import trimesh
import hashlib
import numpy as np
from PIL import Image
from pathlib import Path
from dataclasses import dataclass

class ModelError(Exception):
    pass

@dataclass
class Part:
    vertices: np.ndarray  # (caras, 3, 3)
    uvs: np.ndarray       # (caras, 3, 2)
    texture: Image.Image

@dataclass
class Model:
    name: str
    parts: list[Part]

def load_model(path):
    scene = trimesh.load(path, force="scene")
    groups = {}

    for mesh in scene.dump():
        texture = getattr(mesh.visual.material, "baseColorTexture", None)
        if texture is None or mesh.visual.uv is None:
            raise ModelError(f"{path}: hay una malla sin textura")

        key = hashlib.md5(texture.tobytes()).hexdigest()
        group = groups.setdefault(
            key, {"texture": texture, "vertices": [], "uvs": []})

        group["vertices"].append(mesh.vertices[mesh.faces])
        group["uvs"].append(mesh.visual.uv[mesh.faces])

    return [Part(np.concatenate(g["vertices"]),
                 np.concatenate(g["uvs"]),
                 g["texture"])
            for g in groups.values()]

def normalize(parts, scale=1.0, rotation=0):
    for part in parts:
        part.vertices = part.vertices[..., [0, 2, 1]] * [1, -1, 1]

    points = np.concatenate([p.vertices.reshape(-1, 3) for p in parts])
    low, high = points.min(axis=0), points.max(axis=0)

    center = (low + high) / 2
    center[2] = low[2]
    size = (high - low).max()

    angle = np.radians(rotation)
    turn = np.array([[np.cos(angle), -np.sin(angle), 0],
                     [np.sin(angle),  np.cos(angle), 0],
                     [0, 0, 1]])

    for part in parts:
        part.vertices = (part.vertices - center) / size * scale @ turn.T
    return parts

def load_models(json_path, models_dir):
    try:
        data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ModelError(f"No se puede leer {json_path}: {error}")

    models, errors = {}, []
    for key, entry in data.items():
        try:
            path = Path(models_dir) / entry["file"]
            if not path.is_file():
                raise ModelError(f"no existe {path}")
            parts = normalize(load_model(path),
                              entry.get("scale", 1.0),
                              entry.get("rotation", 0))
            models[int(key)] = Model(entry["name"], parts)
        except KeyError as error:
            errors.append(f"ID {key}: falta el campo {error}")
        except (ModelError, ValueError, TypeError) as error:
            errors.append(f"ID {key}: {error}")

    if errors:
        raise ModelError("\n".join(errors))
    return models