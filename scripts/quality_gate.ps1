param(
    [switch]$RunReport
)

$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptDir
Set-Location $repoRoot

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

$activate = Join-Path $repoRoot ".venv\Scripts\Activate.ps1"
. $activate

python -m pip install -r requirements.txt
python -m ruff check .

$testsPath = Join-Path $repoRoot "tests"
if (Test-Path $testsPath) {
    $tests = Get-ChildItem -Path $testsPath -Filter "test_*.py" -File -ErrorAction SilentlyContinue
    if ($tests.Count -gt 0) {
        python -m pytest -q
    } else {
        Write-Host "No hay tests para ejecutar."
    }
} else {
    Write-Host "No hay carpeta tests."
}

if ($RunReport) {
    python -m scripts.build_report
}

Write-Host "Quality gate finalizado."
