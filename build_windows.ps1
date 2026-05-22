# Build script for Windows — produces dist\MP4toMP3.exe
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

Write-Host "=== MP4 to MP3 Converter - Windows Build ===" -ForegroundColor Cyan

# Install dependencies
Write-Host "`n[1/4] Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt pyinstaller pillow --quiet

# Generate icons
Write-Host "[2/4] Generating icons..." -ForegroundColor Yellow
python make_icon.py

# Clean previous build
Write-Host "[3/4] Cleaning previous build..." -ForegroundColor Yellow
if (Test-Path "dist") { Remove-Item -Recurse -Force "dist" }
if (Test-Path "build") { Remove-Item -Recurse -Force "build" }

# Build executable
Write-Host "[4/4] Building executable with PyInstaller..." -ForegroundColor Yellow
pyinstaller app.spec

$exe = "dist\MP4toMP3.exe"
if (Test-Path $exe) {
    $size = [math]::Round((Get-Item $exe).Length / 1MB, 1)
    Write-Host "`nBuild complete!" -ForegroundColor Green
    Write-Host "Output: $((Resolve-Path $exe).Path) (${size} MB)" -ForegroundColor Green
    Write-Host "`nTo create a desktop shortcut, run:" -ForegroundColor Cyan
    Write-Host "  .\create_shortcut.ps1" -ForegroundColor White
} else {
    Write-Host "Build failed — exe not found." -ForegroundColor Red
    exit 1
}
