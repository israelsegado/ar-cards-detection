from pathlib import Path

PROJECT_ROOT =  Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data"
PHOTOS_DIR = DATA_DIR / "photos"
AUDIO_DIR = DATA_DIR / "audio"
FONTS_DIR = DATA_DIR / "fonts"
CONTENT_JSON = DATA_DIR / "content.json"