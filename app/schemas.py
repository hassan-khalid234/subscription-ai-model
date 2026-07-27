from pydantic import BaseModel
from datetime import date

class Subscription(BaseModel):
    name: str
    cost: float
    last_used: date
    frequency: str
    category: str
