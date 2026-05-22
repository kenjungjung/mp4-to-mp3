# -*- mode: python ; coding: utf-8 -*-
import sys
from pathlib import Path

block_cipher = None

IS_MAC = sys.platform == "darwin"
IS_WIN = sys.platform == "win32"

icon_path = str(Path("assets") / ("icon.icns" if IS_MAC else "icon.ico"))

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=["tkinterdnd2"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="MP4toMP3",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=icon_path,
)

if IS_MAC:
    app = BUNDLE(
        exe,
        name="MP4toMP3.app",
        icon=icon_path,
        bundle_identifier="com.mp4tomp3.app",
        info_plist={
            "CFBundleDisplayName": "MP4 to MP3",
            "CFBundleShortVersionString": "1.0.0",
            "NSHighResolutionCapable": True,
        },
    )
