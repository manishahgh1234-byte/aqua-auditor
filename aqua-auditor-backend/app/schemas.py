from typing import Literal
from pydantic import BaseModel, Field

Region = Literal["Bengaluru", "Virginia", "Dublin", "Oregon", "Frankfurt", "Singapore", "Tokyo", "Sydney"]

class CalcRequest(BaseModel):
    region: Region = Field(...)
    tokens: int = Field(..., ge=0, le=5_000_000)

class CalcResponse(BaseModel):
    region: Region
    tokens: int
    wue_l_per_kwh: float
    energy_kwh_per_token: float
    water_liters: float
    water_ml: int
