from pydantic import BaseModel


class Session(BaseModel):
    customer_id: str | None = None  # set only after verification
    failed_attempts: int = 0