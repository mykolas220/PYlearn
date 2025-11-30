param(
  [int]$Port = 5000
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$root = Resolve-Path "$scriptDir\.."
$rootPath = $root.ProviderPath
$venvPy = Join-Path $rootPath ".venv\Scripts\python.exe"

# Create virtual environment if not present
if (-not (Test-Path $venvPy)){
    Write-Host "Creating virtualenv..."
    python -m venv "$rootPath\.venv"
}

# Use venv python for pip installs and running
$python = $venvPy

Write-Host "Using python: $python"
Write-Host "Installing dependencies (if not present)..."
& $python -m pip install -U pip;
& $python -m pip install -r "$rootPath\requirements.txt"

# check if port is in use
$portConn = Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue
if ($portConn){
    $owning = Get-Process -Id $portConn.OwningProcess -ErrorAction SilentlyContinue
    Write-Warning "Port $Port appears to be in use by process: $($owning.ProcessName) (PID: $($owning.Id))."
    $alt = Read-Host "Would you like to run on a different port instead? (Enter port number or press Enter to cancel)"
    if ($alt -eq '') { Write-Host 'Aborting start.'; exit 1 }
    $Port = [int]$alt
}

# start the app in a cmd process with the PORT env var set so app picks it up
$cmd = "/c set PORT=$Port&& `"$python`" webapp\app.py"
Write-Host "Starting the webapp on port $Port..."
Start-Process -FilePath cmd.exe -ArgumentList $cmd -WorkingDirectory $rootPath
Start-Sleep -Seconds 1
Write-Host "Opening web browser http://127.0.0.1:$Port"
Start-Process "http://127.0.0.1:$Port"

Write-Host "Your app was started and browser opened. If you want to keep the server output visible, run: & \"$python\" webapp\app.py from a shell instead of using this detached start script."