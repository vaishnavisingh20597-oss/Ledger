from ledger.database import get_kpis, save_kpis


def row(label, year, value):
    return {"label": label, "year": year, "value": value}


def test_saved_kpis_can_be_read_back(tmp_path):
    db = tmp_path / "test.db"
    save_kpis(db, "Apple", [row("Total net sales", 2024, 391035.0)])
    assert get_kpis(db, "Apple") == [("revenue", 2024, 391035.0)]


def test_unknown_labels_are_skipped(tmp_path):
    db = tmp_path / "test.db"
    save_kpis(db, "Apple", [row("Other income", 2024, 5.0)])
    assert get_kpis(db, "Apple") == []


def test_saving_twice_does_not_duplicate(tmp_path):
    db = tmp_path / "test.db"
    rows = [row("Net income", 2024, 93736.0)]
    save_kpis(db, "Apple", rows)
    save_kpis(db, "Apple", rows)
    assert len(get_kpis(db, "Apple")) == 1


def test_first_value_is_kept_and_conflict_reported(tmp_path):
    db = tmp_path / "test.db"
    conflicts = save_kpis(db, "Apple", [
        row("Operating income", 2024, 100.0),
        row("Operating income", 2024, 40.0),
    ])
    assert get_kpis(db, "Apple") == [("operating_income", 2024, 100.0)]
    assert conflicts == [("operating_income", 2024, 100.0, 40.0)]