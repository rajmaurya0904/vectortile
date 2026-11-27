"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import vectortile


def test_version_is_set() -> None:
    assert vectortile.__version__
