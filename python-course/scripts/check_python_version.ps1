# Check that the current Python interpreter is compatible with this project
$python = 'python'
try{
  $p = & $python -c "import sys; print(sys.version)" 2>$null
  Write-Host "Python version: $p"
  $major = (& $python -c "import sys; print(sys.version_info.major)")
  $minor = (& $python -c "import sys; print(sys.version_info.minor)")
  $v = "$major.$minor"
  if ($major -lt 3 -or ($major -eq 3 -and $minor -lt 11)){
    Write-Warning "Python 3.11+ recommended. Detected: $v"
    exit 1
  }
  if ($major -eq 3 -and $minor -gt 13){
    Write-Warning "Python version > 3.13 detected. This project supports 3.11..3.13. Proceed with caution."
  }
} catch {
  Write-Error "Python couldn't be executed. Ensure 'python' is on PATH."
  exit 1
}
