import simulator
from app.schemas import IdeEvent


def test_make_event_matches_api_schema():
    # Simulator output must be accepted by the strict API schema
    IdeEvent.model_validate(simulator.make_event())


def test_make_event_is_unique_and_keeps_privacy_flags_off():
    a, b = simulator.make_event(), simulator.make_event()
    assert a["event_id"] != b["event_id"]
    assert not any(a["privacy"].values())


def test_make_event_values_stay_in_expected_ranges():
    for _ in range(50):
        ev = simulator.make_event()
        assert 1 <= ev["diagnostics"]["errors"] <= 3
        assert ev["diagnostics"]["first_error"]["code"] in simulator.CODES
        assert ev["test_state"]["failing_test"] in simulator.TESTS
        assert 1 <= ev["pull_request"]["unresolved_comments"] <= 5


def test_make_event_does_not_mutate_base():
    before = simulator.BASE["diagnostics"].copy()
    simulator.make_event()
    assert simulator.BASE["diagnostics"] == before
