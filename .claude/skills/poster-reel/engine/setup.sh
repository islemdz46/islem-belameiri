#!/bin/bash
# Usage: setup.sh <workdir> <video>. Copies the engine, installs libraries, prepares fonts and the matting model.
set -e; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"/{cut,raw,out,chk}; cp "$2" "$1/in.mp4"; cp "$H"/*.{js,html,py} "$1"; cd "$1"
[ -f package.json ] || npm init -y >/dev/null
npm i --ignore-scripts three esbuild @fontsource/almarai @fontsource/rubik; node node_modules/esbuild/install.js
for w in 3 7 8; do cp node_modules/@fontsource/almarai/files/almarai-arabic-${w}00-normal.woff2 a$w.woff2; done
cp node_modules/@fontsource/rubik/files/rubik-latin-800-normal.woff2 l8.woff2
node_modules/.bin/esbuild obj.js --bundle --minify --outfile=obj.bundle.js
pip install -q numpy scipy onnxruntime faster-whisper
curl -sSfL -o rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
