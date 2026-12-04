#!/bin/sh
# Regenera assets/tailwind.css (correr si cambian las clases de los HTML/JS). Requiere Node.
cd "$(dirname "$0")" && npm install --no-audit --no-fund >/dev/null && \
  npx tailwindcss -c tailwind.config.js -i tailwind-input.css -o ../assets/tailwind.css --minify
