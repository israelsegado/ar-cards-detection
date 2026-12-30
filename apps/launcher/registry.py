from collections.abc import Callable
from dataclasses import dataclass

from PIL import ImageDraw

from apps.curiosities.app import run as run_curiosities
from apps.models3d.app import run as run_models3d

def magnifier_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, size: int) -> None:
    r = size // 3
    width = max(size // 10, 2)
    draw.ellipse((cx - r - 8, cy - r - 8, cx + r - 8, cy + r - 8), outline="white", width=width)
    draw.line((cx + r // 2 - 6, cy + r // 2 - 6, cx + size // 2, cy + size // 2), fill="white", width=width)

def cube_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, size: int) -> None:
    s = size // 3
    width = max(size // 10, 2)
    top, bottom = (cx, cy - s - s // 2), (cx, cy + s + s // 2)
    left_up, right_up = (cx - s, cy - s), (cx + s, cy - s)
    left_down, right_down = (cx - s, cy + s), (cx + s, cy + s)
    center = (cx, cy - s // 2)

    outline = [top, right_up, right_down, bottom, left_down, left_up, top]
    draw.line(outline, fill="white", width=width, joint="curve")
    draw.line([left_up, center, right_up], fill="white", width=width)
    draw.line([center, bottom], fill="white", width=width)

@dataclass(frozen=True)
class AppEntry:
    title: str
    description: str
    color: tuple[int, int, int]  # RGB
    icon: Callable[[ImageDraw.ImageDraw, int, int, int], None]
    run: Callable[..., str]

APPS = [
    AppEntry(
        title="Curiosidades",
        description="Enseña una tarjeta a la cámara y descubre algo nuevo",
        color=(46, 111, 104),
        icon=magnifier_icon,
        run=run_curiosities,
    ),
    AppEntry(
        title="Mi ciudad",
        description="Coloca las tarjetas y construye tu propia ciudad",
        color=(176, 92, 62),
        icon=cube_icon,
        run=run_models3d,
    ),
]