import json

class ContentError(Exception):
    pass

def load_content(json_path, photos_dir):
    try:
        with open(json_path, mode="r", encoding="utf-8") as f:
            json_data = json.load(f)
    except FileNotFoundError as e:
        raise ContentError(f"Content file not found: {json_path}") from e
    except json.JSONDecodeError as e:
        raise ContentError(f"Invalid JSON in {json_path}: {e}") from e

    if not isinstance(json_data, dict) or not json_data:
        raise ContentError("The root must be a non-empty object")

    errors = []

    for card_id, entry in json_data.items():
        if not card_id.isdigit() or int(card_id) > 99:
            errors.append(f"ID {card_id}: must be a number from 0 to 99")

        if not isinstance(entry, dict):
            errors.append(f"ID {card_id}: must be an object")
            continue

        if not _is_text(entry.get("category")):
            errors.append(f"ID {card_id}: missing or empty category")

        items = entry.get("items")
        if not isinstance(items, list) or len(items) < 2:
            errors.append(f"ID {card_id}: items must be a list with at least 2 elements")
            continue

        for index, item in enumerate(items):
            where = f"ID {card_id}, item {index}"

            if not isinstance(item, dict):
                errors.append(f"{where}: must be an object")
                continue

            for field in ("title", "photo", "fact"):
                if not _is_text(item.get(field)):
                    errors.append(f"{where}: missing or empty {field}")

            photo = item.get("photo")
            if _is_text(photo) and not (photos_dir / photo).is_file():
                errors.append(f"{where}: photo not found: {photo}")

    if errors:
        raise ContentError("\n".join(errors))

    return {int(card_id): entry for card_id, entry in json_data.items()}

def _is_text(value):
    return isinstance(value, str) and bool(value.strip())