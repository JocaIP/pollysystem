# Start server using venv; creates venv and installs deps if missing
param(
    [switch]$NoInstall
)

$proj = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $proj

if (!(Test-Path ".venv")) {
    if ($NoInstall) { Write-Error ".venv não encontrado. Rode scripts/install.ps1 primeiro."; exit 1 }
    Write-Host ".venv não existe. Instalando dependências..."
    & "./scripts/install.ps1"
}

$py = Join-Path ".venv\Scripts" "python.exe"
if (!(Test-Path $py)) { Write-Error "Python do venv não encontrado em $py"; exit 1 }

Write-Host "Iniciando servidor com SHOW_UI=1 (frontend visível)..."
$env:SHOW_UI = "1"
& $py server.py
