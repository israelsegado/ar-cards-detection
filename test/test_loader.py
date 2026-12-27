import json
import pytest
from apps.curiosities.content.loader import ContentError, load_content

def test_broken_json(tmp_path):
    path = tmp_path / "content.json"
    path.write_text("{", encoding="utf-8")

    with pytest.raises(ContentError, match="Invalid JSON"):
        load_content(path, tmp_path)

def valid_content():
    return {
        "0": {
            "category": "Rocks",
            "items": [
                {"title": "Pyrite", "photo": "a.png", "fact": "Fact 1"},
                {"title": "Silver", "photo": "b.png", "fact": "Fact 2"},
            ],
        }
    }

def load(tmp_path, data):
    for name in ("a.png", "b.png"):
        (tmp_path / name).touch()
    path = tmp_path / "content.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return load_content(path, tmp_path)


def test_valid_content(tmp_path):
    content = load(tmp_path, valid_content())
    assert list(content) == [0]
    assert len(content[0]["items"]) == 2


def test_missing_file(tmp_path):
    with pytest.raises(ContentError, match="not found"):
        load_content(tmp_path / "nope.json", tmp_path)


def test_broken_json(tmp_path):
    path = tmp_path / "content.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(ContentError, match="Invalid JSON"):
        load_content(path, tmp_path)


def test_non_numeric_id(tmp_path):
    data = {"abc": valid_content()["0"]}
    with pytest.raises(ContentError, match="from 0 to 99"):
        load(tmp_path, data)


def test_single_item(tmp_path):
    data = valid_content()
    data["0"]["items"].pop()
    with pytest.raises(ContentError, match="at least 2"):
        load(tmp_path, data)


def test_empty_field(tmp_path):
    data = valid_content()
    data["0"]["items"][0]["fact"] = "   "
    with pytest.raises(ContentError, match="empty fact"):
        load(tmp_path, data)


def test_missing_photo(tmp_path):
    data = valid_content()
    data["0"]["items"][0]["photo"] = "missing.png"
    with pytest.raises(ContentError, match="photo not found"):
        load(tmp_path, data)