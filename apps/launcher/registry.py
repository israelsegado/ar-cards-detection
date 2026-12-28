from collections.abc import Callable
from dataclasses import dataclass

from PIL import ImageDraw

from apps.curiosities.app import run as run_curiosities

def magnifier_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int, size: int) -> None:
    r = size // 3
    width = max(size // 10, 2)
    draw.ellipse((cx - r - 8, cy - r - 8, cx + r - 8, cy + r - 8), outline="white", width=width)
    draw.line((cx + r // 2 - 6, cy + r // 2 - 6, cx + size // 2, cy + size // 2), fill="white", width=width)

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
]