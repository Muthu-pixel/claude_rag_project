import json

from rag_app.db import queries, returns
from rag_app.schemas.session import Session


def request_return(session: Session, order_id: str, product_id: str, reason: str) -> dict:
    check = returns.check_return(session, order_id, product_id)
    if not check["eligible"] or not reason.strip():
        return check
    session.pending_return = {"order_id": order_id, "product_id": product_id, "reason": reason}
    return check


TOOLS = {
    "verify_customer": queries.verify_customer,
    "get_order_status": queries.get_order_status,
    "check_return": returns.check_return,
    "request_return": request_return,
}


def run_tool(session: Session, name: str, args: dict) -> str:
    if name not in TOOLS:
        return "Unknown tool."
    try:
        return json.dumps(TOOLS[name](session, **args))
    except Exception as error:
        print(f"[tool error] {name}: {error!r}")
        return "The tool failed."