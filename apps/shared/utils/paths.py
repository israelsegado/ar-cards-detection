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
ARUCO_MARKERS_DIR = DATA_DIR / "markers"
MODELS_DIR = DATA_DIR / "models"
MODELS_JSON = DATA_DIR / "models.json"

SAMPLE_DATA_DIR = PROJECT_ROOT / "sample_data"
SAMPLE_PHOTOS_DIR = SAMPLE_DATA_DIR / "photos"
SAMPLE_AUDIO_DIR = SAMPLE_DATA_DIR / "audio"
SAMPLE_FONTS_DIR = SAMPLE_DATA_DIR / "fonts"
SAMPLE_CONTENT_JSON = SAMPLE_DATA_DIR / "content.json"
SAMPLE_ARUCO_MARKERS_DIR = SAMPLE_DATA_DIR / "markers"