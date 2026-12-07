param(
    [switch]$Force,
    [switch]$NoOpen
)

$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $PSScriptRoot
$Motor = Join-Path $PSScriptRoot "motor_mandu.py"
$Preview = Join-Path $PSScriptRoot "preview_fabrica.html"

# Encontra Python automaticamente (venv local -> python -> py)
$VenvPy = "C:\Users\Plutox\.gemini\antigravity\brain\cf384558-e91e-4d1a-939d-aabb695643a2\scratch\.venv\Scripts\python.exe"
if (Test-Path $VenvPy) {
    $Py = $VenvPy
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $Py = "python"
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $Py = "py"
} else {
    throw "Python 3 nao encontrado no sistema."
}

Write-Host "`n=== FABRICA DO MANDU (Lottie .json 100% Vetorial) ===" -ForegroundColor Cyan
if ($Force) {
    & $Py $Motor --force
} else {
    & $Py $Motor
}

if (-not $NoOpen -and (Test-Path $Preview)) {
    Write-Host "`nAbrindo previa no navegador..." -ForegroundColor Green
    Start-Process $Preview
}
