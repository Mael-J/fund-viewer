from fastapi import APIRouter

from app.core.dependencies import MstarSession
from app.services.fund import FundService


router = APIRouter(
    prefix="/api/fund",
    tags=["Funds"]
)


@router.get("/fund_name/{code}",
            summary="Get fund name",
            description="Retrieve fund name from Morningstar using the fund code.",
            tags=["Funds"],
            response_description="Fund name returned by Morningstar"
            )
def get_fund_name(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    return service.get_fund_name(code)


@router.get("/fund_allocation/{code}",
            summary="Get fund allocation",
            description="Retrieve fund allocation from Morningstar using the fund code.",
            tags=["Funds"],
            response_description="Fund allocation returned by Morningstar"
            )
def get_fund_allocation(
    code: str,
    session: MstarSession
):
    service = FundService(session)

    return service.get_fund_allocation(code)


