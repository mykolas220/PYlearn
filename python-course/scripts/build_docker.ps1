param(
    [int]$Port = 5000,
    [string]$ImageName = 'python-course:latest'
)

$root = Resolve-Path "..\"
Set-Location $root.ProviderPath
docker build -t $ImageName .
Write-Host "Docker image built: $ImageName"
Write-Host "Run it with: docker run -p $Port:5000 $ImageName"
