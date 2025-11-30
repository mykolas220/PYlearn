param(
  [int]$Port = 5000
)

# This script assumes a local 'ngrok' executable is available on PATH.
# It starts the Python webapp (non-detached) in a terminal, then starts ngrok on the specified port.

$root = Resolve-Path "..\"
Set-Location $root.ProviderPath

if (-not (Get-Command ngrok -ErrorAction SilentlyContinue)){
    Write-Warning "ngrok not found on PATH. Install it from https://ngrok.com/download"
    exit 1
}

Write-Host "Activating virtualenv and running Flask app in a new terminal..."
$python = Join-Path $root.ProviderPath '.venv\Scripts\python.exe'
if (-not (Test-Path $python)){
    Write-Warning "No virtualenv found — creating one and installing requirements..."
    python -m venv .venv
    & .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
}

Write-Host "Starting server on port $Port..."
Start-Process -FilePath cmd.exe -ArgumentList "/c set PORT=$Port && `"$python`" webapp\app.py" -WorkingDirectory $root.ProviderPath

Start-Sleep -Seconds 2

Write-Host "Starting ngrok to expose http://127.0.0.1:$Port"
Start-Process -FilePath ngrok -ArgumentList "http $Port"
Write-Host "ngrok launched. Get the public URL from the ngrok UI (http://127.0.0.1:4040) or the console."