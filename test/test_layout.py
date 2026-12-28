import pytest

from apps.launcher.layout import compute_layout, tile_at

WIDTH, HEIGHT = 1280, 720

def test_single_tile_is_centered():
    [(x, y, side)] = compute_layout(1, WIDTH, HEIGHT)
    assert (x + side / 2, y + side / 2) == (WIDTH / 2, HEIGHT / 2)

@pytest.mark.parametrize("n", [2, 4])
def test_rows_are_centered(n):
    tiles = compute_layout(n, WIDTH, HEIGHT)
    for row_y in {y for _, y, _ in tiles}:
        row = [(x, side) for x, y, side in tiles if y == row_y]
        last_x, side = row[-1]
        assert row[0][0] == WIDTH - (last_x + side)

def test_six_tiles_fit_without_overlap():
    tiles = compute_layout(6, WIDTH, HEIGHT)
    for i, (x, y, side) in enumerate(tiles):
        assert x >= 0 and y >= 0
        assert x + side <= WIDTH and y + side <= HEIGHT
        for x2, y2, _ in tiles[i + 1:]:
            assert abs(x - x2) >= side or abs(y - y2) >= side

def test_click_inside_and_in_gap():
    tiles = compute_layout(2, WIDTH, HEIGHT)
    x, y, side = tiles[1]
    assert tile_at(tiles, x + side // 2, y + side // 2) == 1
    assert tile_at(tiles, WIDTH // 2, HEIGHT // 2) is None