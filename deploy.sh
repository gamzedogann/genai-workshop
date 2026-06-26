#!/usr/bin/env bash
set -euo pipefail
SERVICE=${1:-genai-mvp}
REGION=${2:-us-central1}

if [ -f .env ]; then
  set -o allexport
  source .env
  set +o allexport
fi

if [ -z "${GEMINI_API_KEY:-}" ]; then
  echo "Error: GEMINI_API_KEY is not set. Lütfen .env dosyasına ekleyin veya shell'de export edin."
  exit 1
fi

gcloud run deploy "$SERVICE" \
  --source . \
  --region "$REGION" \
  --allow-unauthenticated \
  --set-env-vars "GEMINI_API_KEY=${GEMINI_API_KEY},GEMINI_MODEL=${GEMINI_MODEL:-gemini-3-flash-preview}"
