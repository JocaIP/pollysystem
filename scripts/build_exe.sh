#!/usr/bin/env bash
# Build Linux/macOS executable using PyInstaller
# Usage: ./scripts/build_exe.sh

pyinstaller --noconfirm --clean --onefile --windowed --name PlataformaVotacao main.py \
  --add-data "ui:ui" --add-data "app:app" --add-data "ui/styles:ui/styles"
