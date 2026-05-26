# Instala dependências no Windows PowerShell (executar a partir da raiz do projeto)
param(
    [switch]$Force
)

$proj = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $proj

if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Error "Python não encontrado no PATH. Instale o Python 3.10+ e tente novamente."
    exit 1
}

if (Test-Path ".venv" -and -not $Force) {
    Write-Host ".venv já existe. Use -Force para recriar."
} else {
    if (Test-Path ".venv" -and $Force) { Remove-Item -Recurse -Force .venv }
    Write-Host "Criando virtualenv .venv..."
    python -m venv .venv
}

$py = Join-Path ".venv\Scripts" "python.exe"
if (!(Test-Path $py)) {
    Write-Error "Python do venv não encontrado em $py"
    exit 1
}

Write-Host "Atualizando pip..."
& $py -m pip install --upgrade pip

Write-Host "Instalando dependências de requirements.txt (tentando instalar tudo)..."
$ok = $true
try {
    & $py -m pip install -r "requirements.txt"
} catch {
    Write-Warning "Instalação completa falhou. Tentando instalar dependências mínimas..."
    $ok = $false
}

if (-not $ok) {
    & $py -m pip install flask requests pytest
    Write-Host "Instaladas dependências mínimas: flask, requests, pytest"
    Write-Warning "Se precisar do PySide6 (frontend Qt), instale manualmente: & .\.venv\Scripts\python.exe -m pip install PySide6"
}

Write-Host "Execução de verificação: pytest -q"
& $py -m pytest -q

Write-Host "Instalação concluída. Use './run_server.ps1' para iniciar o servidor com UI (PowerShell)."
