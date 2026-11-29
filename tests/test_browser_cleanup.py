import pytest

from scripts.browser_support import owned_sprints
from repolens.storage import list_sprints, save_sprint


@pytest.mark.parametrize("fail,rename", [(False, False), (False, True), (True, False), (True, True)])
def test_owned_cleanup_preserves_existing_and_other_repository(tmp_path, fail, rename):
    db = tmp_path / "acceptance.sqlite3"
    names = {"验收 Sprint unique", "验收 Sprint unique edited"}
    old = save_sprint("demo", "验收 Sprint old", "2026-11-09", "2026-11-14", db)
    other = save_sprint("other", "验收 Sprint unique", "2026-11-09", "2026-11-14", db)
    before = list_sprints("demo", db)

    def exercise():
        with owned_sprints("demo", names, db) as receipt:
            created = save_sprint("demo", "验收 Sprint unique", "2026-11-09", "2026-11-14", db)
            if rename:
                save_sprint("demo", "验收 Sprint unique edited", "2026-11-15", "2026-11-22", db, sprint_id=created)
            if fail:
                raise RuntimeError("injected browser failure")
        return receipt

    if fail:
        with pytest.raises(RuntimeError, match="injected"):
            exercise()
    else:
        assert exercise()["remaining_owned"] == 0
    assert list_sprints("demo", db) == before
    assert list_sprints("demo", db)[0]["id"] == old
    assert list_sprints("other", db)[0]["id"] == other


def test_existing_matching_name_is_never_claimed(tmp_path):
    db = tmp_path / "acceptance.sqlite3"
    save_sprint("demo", "reserved", "2026-11-09", "2026-11-14", db)
    before = list_sprints("demo", db)
    with pytest.raises(ValueError, match="already exists"):
        with owned_sprints("demo", {"reserved"}, db):
            pytest.fail("must not enter test body")
    assert list_sprints("demo", db) == before
