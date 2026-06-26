"""HTTP katmanı — sadece istek/yanıt akışını yönetir (Single Responsibility).

İş mantığı yoktur: veri çekmeyi `data_sources`'a, metin üretmeyi `LLMClient`'a
delege eder.
"""

from __future__ import annotations

import httpx
from fastapi import APIRouter, Depends, HTTPException

from ai_service.data_sources import fetch_product
from ai_service.llm_client import LLMClient
from ai_service.prompts import MAIN_PROMPT
from backend.dependencies import get_llm_client
from backend.schemas import NutriCheckRequest, NutriCheckResponse

router = APIRouter()


@router.post("/nutri-check", response_model=NutriCheckResponse)
async def nutri_check(
    req: NutriCheckRequest,
    llm: LLMClient = Depends(get_llm_client),
) -> NutriCheckResponse:
    try:
        (
            content,
            source_url,
            product_name,
            nutri_score,
            raw_nutriments,
        ) = await fetch_product(req.barcode)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Dış veri kaynağına bağlanırken hata oluştu: {exc}",
        )

    prompt = MAIN_PROMPT.format(content=content)
    result = await llm.generate(prompt)

    return NutriCheckResponse(
        product_name=product_name,
        nutri_score=nutri_score,
        health_summary=result,
        source_url=source_url,
        raw_nutriments=raw_nutriments,
    )
