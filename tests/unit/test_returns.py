from datetime import date

import pytest

from rag_app.core.config import settings
from rag_app.db.database import init_db
from rag_app.db.returns import check_return, create_return
from rag_app.schemas.return_rule import ReturnRule
from rag_app.schemas.session import Session


def fake_rule(product_id):  # no Claude call in tests
    return ReturnRule(returnable=True, window_days=7, conditions=[], exceptions=[])


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "db_path", tmp_path / "test.db")
    monkeypatch.setattr(settings, "app_today", date(2026, 10, 27))
    init_db()


def test_create_then_block_duplicate():
    session = Session(customer_id="C001")
    first = create_return(session, "ORD1001", "P101", "Faulty", fake_rule)
    second = create_return(session, "ORD1001", "P101", "Faulty", fake_rule)
    assert first == {"created": True, "return_id": "RET0002"}
    assert not second["created"] and "RET0002" in second["message"]


def test_other_customers_item_is_blocked():
    session = Session(customer_id="C002")
    assert not create_return(session, "ORD1001", "P101", "x", fake_rule)["created"]


def test_unverified_is_blocked():
    assert not check_return(Session(), "ORD1001", "P101", fake_rule)["eligible"]