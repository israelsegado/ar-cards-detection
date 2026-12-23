import sys

def check_imports() -> bool:
    import cv2 as cv
    import numpy as np
    from apps.shared.utils.paths import SAMPLE_PHOTOS_DIR
    from apps.shared.utils.paths import SAMPLE_CONTENT_JSON
    return True

def check_photo_load() -> bool:
    import json
    import cv2 as cv
    from apps.shared.utils.paths import SAMPLE_PHOTOS_DIR
    from apps.shared.utils.paths import SAMPLE_CONTENT_JSON

    with open(SAMPLE_CONTENT_JSON, mode="r", encoding="utf-8") as f:
        content = json.load(f)

    items = content["1"]["items"]
    for item in items:
        photo = item["photo"]
        reading = cv.imread(str(SAMPLE_PHOTOS_DIR / photo))
        if reading is None:
            print(f"Cannot load photo: {photo}")
            return False

    return True

def check_json() -> bool:
    import json
    from apps.shared.utils.paths import SAMPLE_CONTENT_JSON

    with open(SAMPLE_CONTENT_JSON, mode='r', encoding='utf-8') as f:
        content = json.load(f)

    entry = content["1"]
    category = entry["category"]
    items = entry["items"]
    if not entry:
        print("ID failed.")
        return False
    elif not category:
        print("Category failed.")
        return False
    elif not len(items):
        print("Items failed")
        return False

    return True

CHECKS = [
    check_imports,
    check_photo_load,
    check_json
]

def run() -> bool:
    all_ok = True

    for check in CHECKS:
        try:
            ok = check()
        except Exception as e:
            ok = False
            print(f"ERROR: {e}")

        print(f"{'PASS' if ok else 'FAIL'} {check.__name__}")
        
        if not ok:
            all_ok = False
    return all_ok

if __name__ == "__main__":
    sys.exit(0 if run() else 1)