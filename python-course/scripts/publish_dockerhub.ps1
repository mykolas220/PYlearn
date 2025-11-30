param(
  [string]$Repo = 'python-course',
  [string]$Tag = 'latest'
)

$root = Resolve-Path "..\"
Set-Location $root.ProviderPath

# Attempt to use local venv python for building doc if needed
Write-Host "Building Docker image..."
$Image = "${Repo}:${Tag}"
docker build -t $Image .

if ($LASTEXITCODE -ne 0) { Write-Error "Docker build failed"; exit 1 }

Write-Host "Logging in to DockerHub"
$usr = Read-Host 'DockerHub username'
$pw = Read-Host 'DockerHub password' -AsSecureString
$pb = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($pw))

docker login -u $usr -p $pb
if ($LASTEXITCODE -ne 0) { Write-Error "Docker login failed"; exit 1 }

 $dest = "${usr}/${Repo}:${Tag}"
Write-Host "Tagging and pushing image $Image to $dest"
docker tag $Image $dest
docker push $dest
if ($LASTEXITCODE -ne 0) { Write-Error "Docker push failed"; exit 1 }
Write-Host "Pushed: $dest"

# Cleanup credentials
$pb = ''

Write-Host "Done. Visit https://hub.docker.com/r/$usr/$Repo for your image."