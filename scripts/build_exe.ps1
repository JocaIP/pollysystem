<#
Build Windows executable using PyInstaller.
Usage (PowerShell):
  & .\scripts\build_exe.ps1

Requirements:
- Activate your virtualenv and install pyinstaller (`pip install pyinstaller`).
#>

pyinstaller --noconfirm --clean --onefile --windowed --name PlataformaVotacao main.py \
  --add-data "ui;ui" --add-data "app;app" --add-data "ui/styles;ui/styles"
