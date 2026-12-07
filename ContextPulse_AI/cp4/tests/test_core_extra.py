import os

os.environ["DB_PATH"] = ":memory:"

from app import core  # noqa: E402


def setup_function(_):
    core.init_db()
    core.reset_demo()


def test_reset_demo_restores_seed_counts():
    core.add_survey("extra_1", "x", "TOOLING")
    core.reset_demo()
    counts, total = core.counts()
    assert counts == core.SEED_COUNTS
    assert total == sum(core.SEED_COUNTS.values())


def test_latest_event_unknown_developer_is_none():
    assert core.latest_event("nobody_here") is None


def test_latest_event_returns_most_recent():
    newer = dict(core.BASE_EVENT, event_id="evt_newer")
    core.add_event(newer)
    assert core.latest_event(core.BASE_EVENT["developer_ref"])["event_id"] == "evt_newer"


def test_team_payload_insufficient_data_below_k():
    core.reset_demo()
    c = core._db()
    c.execute("DELETE FROM survey_responses")
    c.commit()
    for i in range(core.K - 1):
        core.add_survey(f"few_{i}", "x", "TOOLING")
    t = core.team_payload()
    assert t["insufficient_data"] is True
    assert all(b["suppressed"] for b in t["blockers"])
