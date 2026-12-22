from git_history.utils import fix_reserved_columns
import pytest


@pytest.mark.parametrize(
    "column,expected",
    (
        ("_id", "_id_"),
        ("_item", "_item_"),
        ("_version", "_version_"),
        ("_commit", "_commit_"),
        ("_item_id", "_item_id_"),
        ("rowid", "rowid_"),
        ("rowid_", "rowid__"),
        ("_id__", "_id___"),
        ("_ID", "_ID_"),
        ("_Commit", "_Commit_"),
        ("_ITEM_ID", "_ITEM_ID_"),
        ("_Version__", "_Version___"),
        ("ROWID", "ROWID_"),
    ),
)
def test_fix_reserved_columns(column, expected):
    item = {column: 1}
    fixed = fix_reserved_columns(item)
    assert fixed == {expected: 1}
    assert item is not fixed


def test_fix_reserved_columns_unchanged_if_no_reserved():
    item = {"id": 1, "version": "v2"}
    fixed = fix_reserved_columns(item)
    assert item is fixed


def test_fix_reserved_columns_mixed_case_underscore_chain():
    item = {"_ID": 1, "_id_": 2, "_ID__": 3, "__ID": 4, "_ıd": 5}
    assert fix_reserved_columns(item) == {
        "_ID_": 1,
        "_id__": 2,
        "_ID___": 3,
        "__ID": 4,
        "_ıd": 5,
    }
    distinct = {"_ıd": 5, "__ID": 4}
    assert fix_reserved_columns(distinct) is distinct


@pytest.mark.parametrize("column", ("_ID\n", "_id\n", "_ID_\n"))
def test_fix_reserved_columns_keeps_trailing_newline(column):
    item = {column: 1}
    assert fix_reserved_columns(item) is item
