# CLAUDE Notes for NutriCheck

Bu dosya, proje geliştirme sürecinde kullanılacak Claude/assistant notlarını içerir.

## Proje hedefi
- NutriCheck demo uygulaması: barkod ile Open Food Facts besin verisi çekmek, Gemini ile sade sağlıklı yorum üretmek.
- `genai-workshop` klasöründeki hazır iskeleti kullanmak.
- Clean Code ve SOLID prensiplerine bağlı kalmak.

## Ana adımlar
1. `ai_service/data_sources.py` içinde Open Food Facts barkod sorgusu implementasyonu.
2. `ai_service/prompts.py` içinde kullanıcıya yönelik net bir prompt oluşturma.
3. `backend/schemas.py` içinde request/response modellerini NutriCheck'e göre düzenleme.
4. `backend/routes.py` içinde `/nutri-check` endpoint akışını yazma.
5. `frontend/app.js` içinde endpoint çağrısını ve sonucu render etme.
6. `README.md` içinde NutriCheck kurulumu ve deploy açıklaması ekleme.

## Dikkat edilecekler
- `routes.py` HTTP mantığından fazla iş çıkarmaz.
- Hata durumlarında 404/400/500 dönüşleri net olmalı.
- Model prompt'u yalnızca API tarafından gönderilen veriye dayanmalı.
- `source_url` varsa frontend'te güvenli şekilde gösterilmeli.
