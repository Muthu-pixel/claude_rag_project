import pytest

from rag_app.core.config import settings
from rag_app.db.database import init_db
from rag_app.db.queries import LOCKED, get_order_status, verify_customer
from rag_app.schemas.session import Session

EMAIL = "aarav.sharma@example.com"


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "db_path", tmp_path / "test.db")
    init_db()


def test_correct_details_verify():
    session = Session()
    ok, _ = verify_customer(session, EMAIL, "ORD1001")
    assert ok and session.customer_id == "C001"


def test_wrong_order_fails():
    session = Session()
    ok, _ = verify_customer(session, EMAIL, "ORD1003")
    assert not ok and session.customer_id is None


def test_locked_after_three_failures():
    session = Session()
    for _ in range(3):
        verify_customer(session, EMAIL, "BAD")
    assert verify_customer(session, EMAIL, "ORD1001") == (False, LOCKED)


def test_cannot_see_other_customers_order():
    session = Session()
    verify_customer(session, EMAIL, "ORD1001")
    assert get_order_status(session, "ORD1003") == []


def test_nothing_before_verification():
    assert get_order_status(Session(), "ORD1001") == []