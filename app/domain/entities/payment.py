
from enum import Enum
from datetime import datetime
from decimal import Decimal
from uuid import uuid4


class PaymentStatus(str, Enum):
    PENDING = "pending"
    AUTHORIZED = "authorized"
    CAPTURED = "captured"
    VOIDED = "voided"
    REFUNDED = "refunded"

class Payment:
    def __init__(self, amount: Decimal, currency: str):
        self.id = str(uuid4())
        self.amount = amount
        self.currency = currency
        self.status = PaymentStatus.PENDING
        self.created_at = datetime.now()

    def authorize(self):
        if self.status != PaymentStatus.PENDING:
            raise ValueError("Only payments pending can be authorized")
        self.status = PaymentStatus.AUTHORIZED

    def capture(self):
        if self.status != PaymentStatus.AUTHORIZED:
            raise ValueError("Only payments authorized can be captured")
        self.status = PaymentStatus.CAPTURED
