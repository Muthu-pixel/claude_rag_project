from pydantic import BaseModel


class ReturnRule(BaseModel):
    returnable: bool
    window_days: int | None
    conditions: list[str]
    exceptions: list[str]