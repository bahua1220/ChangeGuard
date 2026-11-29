"""Ownership-scoped cleanup for browser acceptance against a local demo store."""

from contextlib import contextmanager

from repolens.storage import delete_sprint, list_sprints


@contextmanager
def owned_sprints(repo_key, names, db_path):
    """Clean this run's exact UUID names, including after a failed assertion.

    Run against an isolated local server/store, not a shared production session.
    Existing definitions are never cleanup targets, even if their names look
    like older acceptance-test items.
    """
    names = set(names)
    before = {row["id"]: row for row in list_sprints(repo_key, db_path)}
    if any(row["name"] in names for row in before.values()):
        raise ValueError("Test Sprint name already exists; refusing to claim it.")
    receipt = {"preexisting": len(before), "removed": [], "remaining_owned": None}
    try:
        yield receipt
    finally:
        for row in list_sprints(repo_key, db_path):
            if row["id"] not in before and row["name"] in names:
                delete_sprint(repo_key, row["id"], db_path)
                receipt["removed"].append(row["id"])
        after = {row["id"]: row for row in list_sprints(repo_key, db_path)}
        receipt["remaining_owned"] = sum(row["name"] in names for row in after.values())
        assert receipt["remaining_owned"] == 0, "Owned temporary Sprint was not removed."
        assert all(after.get(key) == row for key, row in before.items()), "An existing Sprint changed during acceptance."
