from math import ceil

MAX_COLUMNS = 3
MAX_SIDE = 300
GAP = 40
MARGIN = 60

Tile = tuple[int, int, int]  # x, y, lado

def compute_layout(n: int, width: int, height: int) -> list[Tile]:
    """Cuadrados centrados, con un máximo de MAX_COLUMNS por fila."""
    if n <= 0:
        return []

    columns = min(n, MAX_COLUMNS)
    rows = ceil(n / MAX_COLUMNS)
    side = min(
        MAX_SIDE,
        (width - 2 * MARGIN - (columns - 1) * GAP) // columns,
        (height - 2 * MARGIN - (rows - 1) * GAP) // rows,
    )

    top = (height - (rows * side + (rows - 1) * GAP)) // 2
    tiles = []
    for row in range(rows):
        in_row = min(MAX_COLUMNS, n - row * MAX_COLUMNS)
        left = (width - (in_row * side + (in_row - 1) * GAP)) // 2
        y = top + row * (side + GAP)
        for column in range(in_row):
            tiles.append((left + column * (side + GAP), y, side))
    return tiles

def tile_at(tiles: list[Tile], px: int, py: int) -> int | None:
    """Índice del cuadrado que contiene el punto, o None."""
    for index, (x, y, side) in enumerate(tiles):
        if x <= px < x + side and y <= py < y + side:
            return index
    return None