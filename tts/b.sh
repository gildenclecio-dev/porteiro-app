#!/bin/bash
cd ~ && rm -rf amostras2 amostras2.zip
curl -sL "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/amostra2.py?t=$(date +%s)" | python3 - eduminicertificados
zip -qr amostras2.zip amostras2 && cloudshell download amostras2.zip
