# NutriCheck 🥗 PRD

## 1. Proje Özeti
NutriCheck, kullanıcıların bir ürünün barkodunu girerek Open Food Facts'ten besin değerlerini çekmesine ve Gemini ile sade, günlük Türkçe sağlık yorumları almasına olanak sağlayan bir demo GenAI uygulamasıdır.

Bu proje, `genai-workshop` klasöründeki mevcut `ai_service`, `backend`, `frontend` yapısını kullanarak doğrudan uygulanacak. Hedefimiz, Clean Code ve SOLID prensiplerine uygun, test edilebilir, modüler ve deploy edilebilir bir MVP üretmektir.

---

## 2. Amaçlar
- *Kullanıcıların* bir barkod kodu girerek ürün besin bilgilerini hızlıca görmesi.
- *Uygulamanın* Open Food Facts gibi ücretsiz, auth gerektirmeyen açık bir API kullanarak doğru veriyi alması.
- *Gemini* ile alınan ham veriyi insan tarafından okunabilir, yanıltıcı olmayan bir sağlık özetine dönüştürmesi.
- *Clean Code* ve *SOLID* prensiplerine uygun katmanlı mimari uygulamak.
- *Cloud Run* veya benzeri container tabanlı bir ortamda canlıya alabilmek.

---

## 3. Hedef Kitle
- Sağlık ve beslenme ile ilgilenen kullanıcılar
- Ürün etiketlerini hızlıca anlamak isteyen bireyler
- Proje geliştiricileri için GenAI + API + web deploy örneği

---

## 4. Kullanıcı Hikayeleri
1. Kullanıcı barkod girdisi alanına ürün barkodunu yazar.
2. Kullanıcı "Kontrol Et" butonuna basar.
3. Sistem Open Food Facts API'den ürünü getirir.
4. Sistem ürünün besin değerlerini ve nutri-score bilgisini Gemini ile yorumlar.
5. Kullanıcı ekranda ürün adı, nutri-score, kısa beslenme özeti ve kaynak bağlantısını görür.
6. Eğer barkod bulunamazsa, kullanıcı dostu bir hata mesajı gösterilir.

---

## 5. Temel Gereksinimler
### 5.1. Fonksiyonel Gereksinimler
- `POST /nutri-check` endpoint'i barkod alır.
- `ai_service/data_sources.py` Open Food Facts API'den ürün verisi çeker.
- `ai_service/prompts.py` Gemini'ye gönderilecek ana prompt'u tanımlar.
- `backend/schemas.py` istek ve yanıt JSON modellerini içerir.
- `backend/routes.py` iş akışını yönetir: barkod -> veri çek -> prompt doldur -> LLM -> cevap.
- `frontend` barkod girişini alır, API çağrısı yapar ve sonucu gösterir.

### 5.2. Non-Fonksiyonel Gereksinimler
- FastAPI ile HTTP servisi.
- `httpx` ile asenkron dış API çağrısı.
- Minimal, sade frontend.
- Kodun test edilebilir olması.
- `README.md` üzerinden çalıştırma ve deploy talimatları.
- Cloud Run deploy desteği.

---

## 6. Mimari ve Teknoloji Yığını
- Python 3.11+
- FastAPI backend
- Pydantic şema doğrulaması
- `httpx` ile dış API çağrısı
- Google GenAI SDK (Gemini) veya mock client
- Frontend: basit vanilla JS ve statik HTML
- Container: Docker
- Deploy: Cloud Run

---

## 7. Veri Kaynağı ve Entegrasyon
### 7.1. Açık Veri Kaynağı
- Open Food Facts API: `https://world.openfoodfacts.org/api/v2/product/{barcode}.json`
- Auth/key gerektirmez
- User-Agent header eklenmeli

### 7.2. Doğrulama
- Barkod yoksa/yanlışsa 404 dönecek.
- API dönüşünde ürün bilgisi eksikse kullanıcıya uygun mesaj gösterilecek.

---

## 8. API Tasarımı
### `POST /nutri-check`
#### İstek
- `barcode: str` — ürün barkod numarası

#### Yanıt
- `product_name: str` — ürün adı
- `nutri_score: str | null` — Nutri-Score değeri
- `health_summary: str` — Gemini tarafından üretilmiş sade yorum
- `source_url: str | null` — Open Food Facts ürün sayfası
- `raw_nutriments: dict | null` — temel besin değerleri

#### Hata
- 404: Barkod bulunamadı veya ürün verisi yok.
- 400: Geçersiz barkod.
- 500: Sunucu hatası / veri kaynağı hatası.

---

## 9. Frontend UX
- Tek sayfa, minimal tasarım.
- Giriş alanı: barkod numarası.
- Buton: "NutriCheck".
- Sonuç kartı: ürün adı, nutri-score, besin özeti, kaynak linki.
- Hata durumunda kullanıcı dostu mesaj.

---

## 10. Clean Code ve SOLID Uygulaması
- `ai_service/data_sources.py`: sadece dış veriyi getirir.
- `ai_service/prompts.py`: sadece prompt template içerir.
- `ai_service/llm_client.py`: soyutlama, Gemini veya mock implementasyonu.
- `backend/routes.py`: sadece HTTP akışını yönetir.
- `backend/schemas.py`: API sözleşmesini tanımlar.
- Yeni iş gereksinimleri için mevcut modüller genişletilebilir; var olan kodu değiştirmeden (Open/Closed) yeni endpoint eklenebilir.
- Tek bir fonksiyon yalnızca tek bir sorumluluk taşır.

---

## 11. Deploy Planı
### Lokal çalışma
1. `python -m venv .venv`
2. `.venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `.env` dosyasına `GEMINI_API_KEY` ve `GEMINI_MODEL` ekle
5. `make run`

### Canlıya alma
1. `gcloud auth login`
2. `gcloud config set project <PROJECT_ID>`
3. `make deploy`
4. Cloud Run URL'ini aç

### Temizlik
- `make teardown`

---

## 12. Proje Dosya Değişiklik Planı
- `ai_service/data_sources.py` → Open Food Facts barkod sorgulama
- `ai_service/prompts.py` → besin yorumu prompt'u
- `backend/schemas.py` → `NutriCheckRequest`, `NutriCheckResponse`
- `backend/routes.py` → `/nutri-check` endpoint
- `frontend/app.js` → yeni endpoint'e POST gönderimi ve sonuç render
- `frontend/index.html` → kullanıcı arayüzü metinlerini NutriCheck'e göre güncelle
- `README.md` → proje çalıştırma ve deploy talimatlarını NutriCheck için güncelleme
- `.claude/CLAUDE.md` → proje açıklaması ve geliştirme notları

---

## 13. Önemli Not
- Bu PRD, mevcut `genai-workshop` iskeletini bozmadan doğrudan bu proje üzerinde ilerlemek için hazırlandı.
- Önce onayını alıp, ardından görev listesi ve implementasyona geçeceğim.
