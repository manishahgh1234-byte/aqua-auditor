from fastapi import APIRouter
from app.services import REGIONAL_WUE_L_PER_KWH

router = APIRouter()

@router.get("/regions")
async def get_regions() -> dict[str, dict[str, dict[str, float]]]:
    return {"regions": {k: {"wue_l_per_kwh": v} for k, v in REGIONAL_WUE_L_PER_KWH.items()}}
