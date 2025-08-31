from app.domain.repositories.payment_repository import PaymentRepository


class InMemoryPaymentRepository(PaymentRepository):
    def __init__(self):
        self._store = {}

    def save(self, payment):
        self._store[payment.id] = payment

    def get(self, payment_id):
        return self._store.get(payment_id)
