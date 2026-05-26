# Run tests inside venv (creates venv/install if needed)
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

& $py -m pytest -q
