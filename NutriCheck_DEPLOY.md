# NutriCheck Deploy Rehberi

## 1. Lokal çalışma
1. `cd c:\Users\gamze\OneDrive\Desktop\techistanbul\genai-workshop`
2. Sanal ortam oluşturun ve etkinleştirin:
   - PowerShell: `python -m venv .venv` sonra `.\.venv\Scripts\Activate.ps1`
3. Bağımlılıkları yükleyin:
   - `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
4. `.env` dosyası oluşturun:
   - `GEMINI_API_KEY=buraya_anahtarini_koy`
   - `GEMINI_MODEL=gemini-3-flash-preview`
5. Uygulamayı çalıştırın:
   - `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8080`
6. Tarayıcıda açın:
   - `http://localhost:8080/`
   - `http://localhost:8080/docs`

## 2. Cloud Run deploy
1. Google Cloud CLI girişi yapın:
   - `gcloud auth login`
2. Proje seçin:
   - `gcloud config set project <PROJECT_ID>`
3. Ortam değişkenlerini ayarlayın:
   - `GEMINI_API_KEY` ve `GEMINI_MODEL` değerlerini Cloud Run'a ekleyin.
4. Deploy edin:
   - `make deploy`
   - veya `./deploy.sh` (WSL / Git Bash kullanın)
5. Deploy tamamlandığında size verilen `*.run.app` URL'ini açın.

## 3. Temizlik
- `make teardown`
- veya `./teardown.sh`

## 4. Notlar
- Cloud Run için `--allow-unauthenticated` ayarı varsayılan; demo için uygundur.
- Üretimde ek kimlik doğrulama ve sınırlandırma eklemek önerilir.
