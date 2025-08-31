from decimal import Decimal
from app.domain.entities.payment import Payment

class ChargePaymentUseCase:
    def __init__(self, payment_repo, acquirer_client):
        self.payment_repo = payment_repo
        self.acquirer_client = acquirer_client

    def execute(self, amount: Decimal, currency: str):
        payment = Payment(amount=amount, currency=currency)

        auth_result = self.acquirer_client.authorize(payment)

        if not auth_result.success:
            raise Exception("Payment authorization failed")

        payment.authorize()

        capture_result = self.acquirer_client.capture(payment)

        if not capture_result.success:
            raise Exception("Payment capture failed")

        payment.capture()

        try:
            self.payment_repo.save(payment)
            return payment
        except Exception as e:
            # TODO retry payment save in a circuit breake before raising
            raise e
