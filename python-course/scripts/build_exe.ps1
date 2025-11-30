# Build the webapp into a single Windows executable using PyInstaller
# Requires Python 3.13 on the system, with packages installed.
param(
  [string]$SpecName = "python-course",
  [int]$Port = 5000
)

$root = Resolve-Path "..\"
$root = Join-Path $PSScriptRoot '..' | Resolve-Path
$python = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path $python)){
    Write-Warning "Virtualenv not found, creating one (and installing requirements)."
    python -m venv "$root\.venv"
    $python = Join-Path $root '.venv\Scripts\python.exe'
}

& $python -m pip install -U pip
& $python -m pip install -r "$root\requirements.txt"
& $python -m pip install pyinstaller

# Create a small wrapper entrypoint file that bootstraps the server with desired port
$entry = @"
import os
from webapp.app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', $Port))
    host = os.environ.get('HOST', '127.0.0.1')
    print(f"Starting app from exe on {host}:{port}")
    app.run(debug=True, host=host, port=port)
"@

$bootpy = Join-Path $root 'scripts' 'start_app_for_exe.py'
Set-Content -Path $bootpy -Value $entry -Encoding utf8

Write-Host "Creating executable using PyInstaller. This may take a while..."
Set-Location $root
& $python -m PyInstaller --noconfirm --onefile --add-data "course;course" --add-data "webapp;webapp" --name $SpecName $bootpy

Write-Host "Build complete. Check the dist folder for the executable: dist\$SpecName.exe"
Write-Host "You can run: dist\$SpecName.exe and then open http://127.0.0.1:5000"

# Cleanup bootpy
Remove-Item $bootpy -Force
