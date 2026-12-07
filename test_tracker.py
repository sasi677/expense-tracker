import os, tempfile, pytest
import storage, tracker


@pytest.fixture(autouse=True)
def temp_file(monkeypatch):
    path = os.path.join(tempfile.mkdtemp(), "test.json")
    monkeypatch.setattr(storage, "DATA_FILE", path)


def test_add_and_list():
    tracker.add_expense(250, "Food", "lunch", "2026-12-01")
    items = tracker.list_expenses()
    assert len(items) == 1 and items[0]["category"] == "food"


def test_invalid_amount_and_date():
    with pytest.raises(ValueError):
        tracker.add_expense(-5, "food")
    with pytest.raises(ValueError):
        tracker.add_expense(10, "food", expense_date="01-12-2026")


def test_ids_increment_and_delete():
    tracker.add_expense(10, "a")
    tracker.add_expense(20, "b")
    assert tracker.delete_expense(1) is True
    assert tracker.delete_expense(99) is False
    assert tracker.add_expense(5, "c")["id"] == 3


def test_filter_and_summary():
    tracker.add_expense(100, "food", expense_date="2026-11-10")
    tracker.add_expense(200, "food", expense_date="2026-12-02")
    tracker.add_expense(50, "travel", expense_date="2026-12-03")
    assert len(tracker.list_expenses(month="2026-12")) == 2
    total, by_cat = tracker.summary(month="2026-12")
    assert total == 250 and by_cat == {"food": 200, "travel": 50}


# ---------- Web API tests ----------
def test_web_api():
    from app import app
    c = app.test_client()
    r = c.post("/api/expenses", json={"amount": "120", "category": "Food", "date": "2026-12-01"})
    assert r.status_code == 201
    assert c.post("/api/expenses", json={"amount": "-5", "category": "x"}).status_code == 400
    assert c.get("/api/summary").get_json()["total"] == 120
    assert c.get("/").status_code == 200
    assert c.delete("/api/expenses/1").status_code == 204
    assert c.delete("/api/expenses/1").status_code == 404
