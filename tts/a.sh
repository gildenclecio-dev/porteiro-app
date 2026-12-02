#!/bin/bash
# Amostras de voz: ativa a API (se precisar), gera e baixa amostras.zip para o computador.
set -e
gcloud services enable texttospeech.googleapis.com --project eduminicertificados
cd ~ && rm -rf amostras amostras.zip
curl -sL "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/amostra.py?t=$(date +%s)" | python3 - eduminicertificados
zip -qr amostras.zip amostras && ls -la amostras && cloudshell download amostras.zip
