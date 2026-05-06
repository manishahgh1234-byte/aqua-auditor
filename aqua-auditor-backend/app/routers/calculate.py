from fastapi import APIRouter
from loguru import logger
from app.schemas import CalcRequest, CalcResponse
from app.services import calculate_water_footprint

router = APIRouter()

@router.post("/calculate", response_model=CalcResponse)
async def calculate_endpoint(payload: CalcRequest) -> CalcResponse:
    logger.info(f"Calculating footprint for Region: {payload.region}, Tokens: {payload.tokens:,}")
    result = calculate_water_footprint(payload)
    logger.success(f"Calculation complete: {result.water_ml:,} ml water footprint.")
    return result
