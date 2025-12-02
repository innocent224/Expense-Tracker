from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Expense:
    id: Optional[int]
    date: str  # ISO date YYYY-MM-DD
    amount: float
    category: str
    description: str = ""
    payment_method: str = ""
    tags: str = ""

    def __post_init__(self):
        # validate/normalize date
        try:
            datetime.fromisoformat(self.date)
        except Exception:
            raise ValueError("date must be in YYYY-MM-DD format")
