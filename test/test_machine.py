from apps.curiosities.state.machine import CardMachine

def confirm(machine, card_id):
    for now in [0.0, 0.25, 0.5, 0.75, 1.0]:
        machine.update(card_id, now)


def test_active_expires_after_one_second():
    machine = CardMachine()
    confirm(machine, 7)

    assert machine.update(None, 1.75) == (7, False)
    assert machine.update(None, 2.0) == (None, False)


def test_seeing_active_keeps_it_alive():
    machine = CardMachine()
    confirm(machine, 7)
    machine.update(7, 1.75)

    assert machine.update(None, 2.5) == (7, False)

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

def test_brief_other_card_keeps_active():
    machine = CardMachine()
    confirm(machine, 7)

    machine.update(3, 1.25)
    machine.update(7, 1.5)

    assert machine.update(7, 1.75) == (7, False)

def test_marker_zero_works():
    machine = CardMachine()
    confirm(machine, 0)

    assert machine.update(0, 1.25) == (0, False)

def test_card_can_be_reactivated():
    machine = CardMachine()
    confirm(machine, 7)
    machine.update(None, 2.0)   # lleva 1 s sin verse: se desactiva

    for now in [2.25, 2.5, 2.75, 3.0]:
        assert machine.update(7, now) == (None, False)

    assert machine.update(7, 3.25) == (7, True)