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
