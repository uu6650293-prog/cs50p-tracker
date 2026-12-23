from pathlib import Path
import pytest

from project import (
    add_record,
    calculate_average,
    load_records,
    meets_target,
    save_records,
)


def test_add_record():
    records = add_record([], "TypingClub", 45.0)
    assert records == [{"name": "TypingClub", "score": 45.0}]

    with pytest.raises(ValueError):
        add_record([], "   ", 45.0)

    with pytest.raises(ValueError):
        add_record([], "TypingClub", -1.0)


def test_calculate_average():
    assert calculate_average([]) == 0.0
    assert calculate_average([40.0, 60.0]) == 50.0


def test_meets_target():
    assert meets_target(50.0, 50.0) is True
    assert meets_target(49.9, 50.0) is False


def test_save_and_load_records(tmp_path: Path):
    path = tmp_path / "records.csv"
    sample = [{"name": "Physics", "score": 90.0}]
    save_records(path, sample)
    assert load_records(path) == sample