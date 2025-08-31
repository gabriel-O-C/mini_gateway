from fastapi import APIRouter, Depends

from app.domain.repositories.memory_payment_repository import InMemoryPaymentRepository
from app.infra.services.fake_acquirer_client import FakeAcquirerClient
from app.interfaces.api.schemas import ChargeRequest, ChargeResponse
from app.use_cases.charge_payment_use_case import ChargePaymentUseCase


router = APIRouter()

def get_use_case():
    repo = InMemoryPaymentRepository()
    acquirer = FakeAcquirerClient()
    return ChargePaymentUseCase(repo, acquirer)

@router.post("/charge", response_model=ChargeResponse)
def charge(request: ChargeRequest, use_case: ChargePaymentUseCase = Depends(get_use_case)):
    payment = use_case.execute(amount=request.amount, currency=request.currency)

    return ChargeResponse(
        id=payment.id,
        amount=payment.amount,
        currency=payment.currency,
        status=payment.status,
    )
