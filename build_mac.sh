#!/bin/bash
# Build script for macOS — produces dist/MP4toMP3.app
set -e

echo "=== MP4 to MP3 Converter - macOS Build ==="

# Install dependencies
echo ""
echo "[1/4] Installing Python dependencies..."
pip3 install -r requirements.txt pyinstaller pillow --quiet

# Generate icons
echo "[2/4] Generating icons..."
python3 make_icon.py

# Clean previous build
echo "[3/4] Cleaning previous build..."
rm -rf dist build

# Build .app bundle
echo "[4/4] Building .app with PyInstaller..."
pyinstaller app.spec

APP="dist/MP4toMP3.app"
if [ -d "$APP" ]; then
    SIZE=$(du -sh "$APP" | cut -f1)
    echo ""
    echo "Build complete!"
    echo "Output: $(realpath "$APP") ($SIZE)"
    echo ""
    echo "To install, drag MP4toMP3.app to your Applications folder:"
    echo "  cp -r dist/MP4toMP3.app /Applications/"
    echo ""
    echo "Or open directly:"
    echo "  open dist/MP4toMP3.app"
else
    echo "Build failed — .app not found."
    exit 1
fi
