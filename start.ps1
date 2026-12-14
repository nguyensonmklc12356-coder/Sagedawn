$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path

# Ensure fnm Node.js is on PATH if present
$fnmExe = Get-Command fnm -ErrorAction SilentlyContinue
if ($fnmExe) {
    fnm env --use-on-cd | Out-String | Invoke-Expression
}

Write-Host "=== 1/3 Khoi tao & Seed Backend (FastAPI) ===" -ForegroundColor Cyan
Push-Location "$Root\backend"
if (-not (Test-Path ".venv")) {
    python -m venv .venv
}
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -q
.\.venv\Scripts\python.exe -m app.seed
Pop-Location

Write-Host "=== 2/3 Cai dat Frontend (React + Vite) ===" -ForegroundColor Cyan
Push-Location "$Root\frontend"
if (-not (Test-Path "node_modules")) {
    npm.cmd install
}
Pop-Location

Write-Host "=== 3/3 Khoi dong Backend (:8000) & Frontend (:5173) ===" -ForegroundColor Green
$backendProc = Start-Process -FilePath "$Root\backend\.venv\Scripts\python.exe" `
    -ArgumentList "-m", "uvicorn", "app.main:app", "--reload", "--port", "8000" `
    -WorkingDirectory "$Root\backend" -PassThru

try {
    Push-Location "$Root\frontend"
    npm.cmd run dev
} finally {
    Pop-Location
    if ($backendProc -and -not $backendProc.HasExited) {
        Stop-Process -Id $backendProc.Id -Force
    }
}
