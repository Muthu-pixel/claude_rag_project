from datetime import date, datetime

from rag_app.agent.eligibility import check_eligibility
from rag_app.core.config import settings
from rag_app.db.database import get_connection
from rag_app.db.queries import fetch_all, get_order_status
from rag_app.generation.rules import extract_rule
from rag_app.schemas.session import Session


def check_return(session: Session, order_id: str, product_id: str, get_rule=extract_rule) -> dict:
    order_id, product_id = order_id.strip().upper(), product_id.strip().upper()
    items = get_order_status(session, order_id)  # only the verified customer's orders
    item = next((i for i in items if i["product_id"] == product_id), None)
    if item is None:
        return {"eligible": False, "message": "That item was not found in your orders."}

    existing = fetch_all(
        "SELECT return_id FROM returns WHERE order_id = ? AND product_id = ?",
        (order_id, product_id),
    )
    if existing:
        return {"eligible": False, "message": f"A return already exists: {existing[0]['return_id']}."}

    rule = get_rule(product_id)
    eligible, message = check_eligibility(
        rule,
        date.fromisoformat(item["order_date"]),
        item["order_status"],
        settings.app_today or date.today(),
    )
    return {
        "eligible": eligible,
        "message": message,
        "conditions": rule.conditions if rule else [],
        "quantity": item["quantity"],
    }


def create_return(session: Session, order_id: str, product_id: str, reason: str, get_rule=extract_rule) -> dict:
    order_id, product_id = order_id.strip().upper(), product_id.strip().upper()
    check = check_return(session, order_id, product_id, get_rule)  # always recheck
    if not check["eligible"]:
        return {"created": False, "message": check["message"]}
    if not reason.strip():
        return {"created": False, "message": "A return reason is required."}

    connection = get_connection()
    try:
        with connection:  # commits, or rolls back on error
            number = connection.execute(
                "SELECT COALESCE(MAX(CAST(SUBSTR(return_id, 4) AS INTEGER)), 0) + 1 FROM returns"
            ).fetchone()[0]
            return_id = f"RET{number:04d}"
            connection.execute(
                "INSERT INTO returns VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (return_id, order_id, product_id, session.customer_id, check["quantity"],
                 reason.strip()[:500], "REQUESTED", datetime.now().isoformat(sep=" ", timespec="seconds")),
            )
    finally:
        connection.close()
    return {"created": True, "return_id": return_id}