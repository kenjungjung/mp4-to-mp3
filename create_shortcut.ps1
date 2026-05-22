# Creates a desktop shortcut pointing to the built MP4toMP3.exe
$exePath = Resolve-Path "dist\MP4toMP3.exe" -ErrorAction Stop
$iconPath = Resolve-Path "assets\icon.ico" -ErrorAction Stop
$desktop = [Environment]::GetFolderPath("Desktop")
$shortcutPath = Join-Path $desktop "MP4 to MP3.lnk"

$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)
$shortcut.TargetPath = $exePath.Path
$shortcut.IconLocation = $iconPath.Path
$shortcut.Description = "MP4 to MP3 変換ツール"
$shortcut.Save()

Write-Host "Shortcut created: $shortcutPath" -ForegroundColor Green
