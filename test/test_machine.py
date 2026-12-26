from apps.curiosities.state.machine import CardMachine


def test_confirma_tras_un_segundo():
    machine = CardMachine()

    for now in [0.0, 0.25, 0.5, 0.75]:
        assert machine.update(7, now) == (None, False)

    assert machine.update(7, 1.0) == (7, True)
    assert machine.update(7, 1.25) == (7, False)