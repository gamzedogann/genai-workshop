"""Veri kaynağı katmanı — NutriCheck için Open Food Facts ürünü çeker.

Bu modül HTTP/LLM bilmez. Barkod alır, ürün bilgilerini paketler ve
routes.py için hem model içeriğini hem de kaynak URL'ini döndürür.
"""

from __future__ import annotations

import httpx

OPEN_FOOD_FACTS_BASE = "https://world.openfoodfacts.org/api/v2/product"

NUTRIMENT_LABELS: dict[str, str] = {
    "energy-kcal_100g": "Kalori (kcal)",
    "fat_100g": "Yağ (g)",
    "saturated-fat_100g": "Doymuş Yağ (g)",
    "carbohydrates_100g": "Karbonhidrat (g)",
    "sugars_100g": "Şeker (g)",
    "fiber_100g": "Lif (g)",
    "proteins_100g": "Protein (g)",
    "salt_100g": "Tuz (g)",
}


def _format_nutriments(nutriments: dict) -> str:
    lines: list[str] = []
    for key, label in NUTRIMENT_LABELS.items():
        value = nutriments.get(key)
        if isinstance(value, (int, float)):
            lines.append(f"- {label}: {value}")

    if not lines:
        return "Besin değerleri mevcut değil."

    return "\n".join(lines)


async def fetch_product(
    barcode: str,
) -> tuple[str, str, str, str | None, dict[str, float] | None]:
    barcode = barcode.strip()
    if not barcode:
        raise ValueError("Barkod boş olamaz.")

    url = f"{OPEN_FOOD_FACTS_BASE}/{barcode}.json"
    headers = {"User-Agent": "NutriCheck-Workshop/1.0 (+https://example.com)"}
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()

    if data.get("status") != 1 or "product" not in data:
        raise ValueError("Ürün bulunamadı. Barkodu kontrol edin.")

    product = data["product"]
    product_name = (
        product.get("product_name")
        or product.get("generic_name")
        or "İsim bilgisi yok"
    )
    brands = product.get("brands") or "Bilinmiyor"
    categories = product.get("categories") or "Bilinmiyor"
    nutri_score = product.get("nutriscore_grade")
    nutriments = product.get("nutriments", {}) or {}

    nutriment_text = _format_nutriments(nutriments)
    content_lines = [
        f"Ürün adı: {product_name}",
        f"Marka: {brands}",
        f"Kategori: {categories}",
        f"Nutri-Score: {nutri_score or 'Bilinmiyor'}",
        "Besin değerleri (100g):",
        nutriment_text,
    ]
    content = "\n".join(content_lines)

    product_url = product.get("url")
    if not product_url:
        product_url = f"https://world.openfoodfacts.org/product/{barcode}"

    raw_nutriments = {
        label: value
        for label, value in nutriments.items()
        if label in NUTRIMENT_LABELS and isinstance(value, (int, float))
    }

    return content, product_url, product_name, nutri_score, raw_nutriments or None
