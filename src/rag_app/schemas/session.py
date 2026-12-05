from pydantic import BaseModel


class Session(BaseModel):
    customer_id: str | None = None  # set only after verification
    failed_attempts: int = 0
    pending_return: dict | None = None  # waiting for the customer's "yes"