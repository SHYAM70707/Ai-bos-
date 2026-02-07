from fastapi import APIRouter, Request
from utils.gst_penalty_calculator import calculate_gst_penalty

router = APIRouter(prefix="/gst", tags=["GST"])

@router.post("/calculate-penalty")
async def gst_penalty_api(data: dict, request: Request):
    result = calculate_gst_penalty(
        delay_days=data["delay_days"],
        tax_amount=data["tax_amount"],
        is_nil_return=data["is_nil_return"]
    )
    return result
