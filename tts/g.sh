#!/bin/bash
# Grava todas as falas do app com a voz do Google e baixa ~/audios.zip para o computador.
set -e
cd ~ && rm -rf audio audios.zip
pip3 install -q --user lameenc 2>/dev/null || pip3 install -q --break-system-packages --user lameenc
curl -sL "https://raw.githubusercontent.com/gildenclecio-dev/porteiro-app/main/tts/gerar.py?t=$(date +%s)" -o gerar.py
python3 gerar.py eduminicertificados "$1"
cloudshell download audios.zip
