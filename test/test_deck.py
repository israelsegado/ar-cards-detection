from apps.curiosities.content.deck import ContentDeck

CONTENT = {"0": {"items": ["gold", "silver", "ruby"]}}

def test_draws_all_before_repeating():
    deck = ContentDeck(CONTENT)
    results = [deck.draw(0) for _ in range(3)]

    print(results, deck.drawn)
    assert sorted(results) == sorted(CONTENT["0"]["items"])

def test_no_repeat_between_rounds():
    deck = ContentDeck(CONTENT)
    previous = None

    for _ in range(100):
        item = deck.draw(0)
        assert item != previous
        previous = item


def test_unknown_marker_returns_none():
    assert ContentDeck(CONTENT).draw(9) is None