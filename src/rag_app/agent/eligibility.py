from datetime import date, timedelta

from rag_app.schemas.return_rule import ReturnRule


def check_eligibility(
    rule: ReturnRule | None, order_date: date, order_status: str, today: date
) -> tuple[bool, str]:
    if rule is None:
        return False, "No return policy found for this product."
    if order_status != "DELIVERED":
        return False, "Only delivered orders can be returned."
    if not rule.returnable:
        return False, "This product is not returnable."
    if rule.window_days is None:
        return False, "The return window is unclear."

    last_day = order_date + timedelta(days=rule.window_days)
    if today > last_day:
        return False, f"The return window ended on {last_day}."
    return True, f"Eligible until {last_day}."


if __name__ == "__main__":
    rule = ReturnRule(returnable=True, window_days=7, conditions=[], exceptions=[])
    for today in [date(2026, 10, 29), date(2026, 10, 30)]:
        print(today, check_eligibility(rule, date(2026, 10, 22), "DELIVERED", today))