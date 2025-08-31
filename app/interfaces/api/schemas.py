from decimal import Decimal
from pydantic import BaseModel, condecimal

class ChargeRequest(BaseModel):
    amount: condecimal(gt=0)
    currency: str


class ChargeResponse(BaseModel):
    id: str
    amount: Decimal
    currency: str
    status: str
