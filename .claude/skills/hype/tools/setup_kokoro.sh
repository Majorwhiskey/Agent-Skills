#!/usr/bin/env bash
# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# One-time setup of the offline Kokoro voice for narrate.py --engine kokoro (~340 MB, needs uv).
set -euo pipefail
K=~/.cache/hype/kokoro
mkdir -p "$K"
[ -x "$K/.venv/bin/python" ] || uv venv -q --python 3.12 "$K/.venv"
uv pip install -q --python "$K/.venv/bin/python" kokoro-onnx soundfile
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$K/kokoro-v1.0.onnx" ] || curl -sSL -o "$K/kokoro-v1.0.onnx" "$R/kokoro-v1.0.onnx"
[ -s "$K/voices-v1.0.bin" ] || curl -sSL -o "$K/voices-v1.0.bin" "$R/voices-v1.0.bin"
echo "kokoro ready in $K"
