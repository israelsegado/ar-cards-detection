from apps.curiosities.state.machine import CardMachine


def test_confirms_after_one_second():
    machine = CardMachine()

    for now in [0.0, 0.25, 0.5, 0.75]:
        assert machine.update(7, now) == (None, False)

    assert machine.update(7, 1.0) == (7, True)
    assert machine.update(7, 1.25) == (7, False)

def test_short_flicker_keeps_candidate_age():
    machine = CardMachine()
    for now in [0.0, 0.25, 0.5]:
        machine.update(7, now)
    machine.update(None, 0.625)

    assert machine.update(7, 0.75) == (None, False)
    assert machine.update(7, 1.0) == (7, True)


def test_long_gap_restarts_count():
    machine = CardMachine()
    machine.update(7, 0.0)
    machine.update(7, 0.25)
    machine.update(None, 0.5)

    for now in [0.75, 1.0, 1.25, 1.5]:
        assert machine.update(7, now) == (None, False)

    assert machine.update(7, 1.75) == (7, True)