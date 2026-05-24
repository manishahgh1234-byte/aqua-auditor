import math
from app.schemas import Region, CalcRequest, CalcResponse

REGIONAL_WUE_L_PER_KWH: dict[Region, float] = {
    "Bengaluru": 2.1,
    "Virginia": 1.8,
    "Dublin": 1.2,
    "Oregon": 1.1,
    "Frankfurt": 1.4,
    "Singapore": 2.0,
    "Tokyo": 1.5,
    "Sydney": 1.3,
}

DEFAULT_ENERGY_KWH_PER_TOKEN = 0.5 / (50.0 * REGIONAL_WUE_L_PER_KWH["Virginia"])

def calculate_water_footprint(payload: CalcRequest) -> CalcResponse:
    wue = float(REGIONAL_WUE_L_PER_KWH[payload.region])
    energy_kwh_per_token = float(DEFAULT_ENERGY_KWH_PER_TOKEN)
    water_liters = float(payload.tokens) * energy_kwh_per_token * wue
    water_ml = int(math.floor(water_liters * 1000.0 + 0.5))

    return CalcResponse(
        region=payload.region,
        tokens=payload.tokens,
        wue_l_per_kwh=wue,
        energy_kwh_per_token=energy_kwh_per_token,
        water_liters=water_liters,
        water_ml=water_ml,
    )
