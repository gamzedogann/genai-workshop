# NutriCheck Görev Listesi

## Tamamlananlar
- [x] NutriCheck PRD dosyası oluşturuldu.
- [x] `ai_service/data_sources.py` Open Food Facts barkod sorgusu için güncellendi.
- [x] `ai_service/prompts.py` NutriCheck Gemini prompt'u ile dolduruldu.
- [x] `backend/schemas.py` NutriCheck request/response modelleriyle değiştirildi.
- [x] `backend/routes.py` `/nutri-check` endpoint'i yazıldı.
- [x] `frontend/index.html` NutriCheck arayüzüne uyarlanarak güncellendi.
- [x] `frontend/app.js` NutriCheck API çağrısı ve sonuç render işlemi eklendi.
- [x] `README.md` NutriCheck odaklı proje açıklamasıyla güncellendi.
- [x] Sanal ortam bağımlılıkları yüklendi ve backend dosyaları import edildi.
- [x] `TestClient` ile `/nutri-check` endpoint'i doğrulandı.

## Kalanlar
- [ ] Cloud Run deploy ve canlı URL doğrulaması.
- [ ] Canlı ortamda son bir uçtan uca test.

## Sonraki adımlar
1. `c:\Users\gamze\OneDrive\Desktop\techistanbul\genai-workshop` dizininde `.env` oluşturun.
2. `GEMINI_API_KEY` ve `GEMINI_MODEL` değerlerini `.env` içinde ayarlayın.
3. Yerel çalıştırma ve doğrulama için `python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8080` komutunu kullanın.
4. Canlı deploy için `make deploy` veya `deploy.sh` kullanın.
