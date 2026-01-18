from pydantic import BaseModel, validator
from datetime import datetime, date

class Subscription(BaseModel):
    name: str
    cost: float
    last_used: date
    frequency: str
    category: str

    @validator("last_used", pre=True)
    def parse_last_used(cls, v):
        # Accept string and convert to date
        if isinstance(v, str):
            for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
                try:
                    return datetime.strptime(v, fmt).date()
                except:
                    continue
        return v