from rag_app.db.database import get_connection
from rag_app.schemas.session import Session

MAX_ATTEMPTS = 3
FAILED = "We couldn't verify those details."
LOCKED = "Too many failed attempts. Please contact support."


def fetch_all(sql: str, params: tuple) -> list[dict]:
    connection = get_connection()
    try:
        return [dict(row) for row in connection.execute(sql, params)]
    finally:
        connection.close()


def verify_customer(session: Session, email: str, order_id: str) -> tuple[bool, str]:
    if session.failed_attempts >= MAX_ATTEMPTS:
        return False, LOCKED

    rows = fetch_all(
        """SELECT c.customer_id FROM customers c
           JOIN orders o ON o.customer_id = c.customer_id
           WHERE lower(c.email) = ? AND o.order_id = ?""",
        (email.strip().lower(), order_id.strip().upper()),
    )
    if not rows:
        session.failed_attempts += 1
        return False, FAILED

    session.customer_id = rows[0]["customer_id"]
    return True, "Verified."


def get_order_status(session: Session, order_id: str) -> list[dict]:
    if session.customer_id is None:
        return []
    return fetch_all(
        """SELECT o.order_id, o.product_id, p.product_name, o.quantity,
                  o.order_date, o.order_status, o.delivery_date
           FROM orders o JOIN products p ON p.product_id = o.product_id
           WHERE o.order_id = ? AND o.customer_id = ?""",
        (order_id.strip().upper(), session.customer_id),
    )