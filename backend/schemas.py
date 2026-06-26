"""Pydantic request/response şemaları — NutriCheck API sözleşmesi.

FastAPI bunları otomatik doğrular ve /docs (Swagger) içinde gösterir.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class NutriCheckRequest(BaseModel):
    barcode: str = Field(..., description="Open Food Facts için ürün barkod numarası")


class NutriCheckResponse(BaseModel):
    product_name: str = Field(..., description="Ürün adı")
    nutri_score: str | None = Field(None, description="Nutri-Score değeri")
    health_summary: str = Field(..., description="Gemini tarafından üretilen beslenme özeti")
    source_url: str | None = Field(None, description="Open Food Facts ürün sayfası")
    raw_nutriments: dict[str, float] | None = Field(
        None, description="Ham besin değerleri (örn. sugar, fat, protein)"
    )
