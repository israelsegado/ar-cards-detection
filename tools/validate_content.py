import sys

from apps.shared.utils.paths import CONTENT_JSON, PHOTOS_DIR
from apps.curiosities.content.loader import load_content, ContentError

def main():
    try:
        content = load_content(json_path=CONTENT_JSON, photos_dir=PHOTOS_DIR)
        for card_id, entry in content.items():
            print(f"ID {card_id}: {entry['category']} ({len(entry['items'])} items)")
    except ContentError as e:
        print(f"Error ocurred while loading the data: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()