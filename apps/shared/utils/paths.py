import sys
from pathlib import Path

frozen = getattr(sys, "frozen", False)

if frozen:
    exe_path = Path(sys.executable)
    PROJECT_ROOT = exe_path.parent
else:
    PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data"
PHOTOS_DIR = DATA_DIR / "photos"
AUDIO_DIR = DATA_DIR / "audio"
FONTS_DIR = DATA_DIR / "fonts"
CONTENT_JSON = DATA_DIR / "content.json"