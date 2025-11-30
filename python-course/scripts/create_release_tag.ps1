param(
    [string]$Tag = 'v1.0.0',
    [string]$Message = 'Release'
)

# Creates an annotated git tag and pushes it to origin to trigger CI
$root = Resolve-Path "..\"
Set-Location $root.ProviderPath

if (-not (Get-Command git -ErrorAction SilentlyContinue)){
    Write-Error "Git not found on PATH. Install Git before running this script."
    exit 1
}

Write-Host "Creating annotated tag $Tag"
git tag -a $Tag -m "$Message"
Write-Host "Pushing tag to origin"
git push origin $Tag
if ($LASTEXITCODE -ne 0){Write-Error 'Failed to push tag to origin. Check remote or credentials.'; exit 1 }

Write-Host "Tag pushed. The GitHub Actions workflow will build and upload artifacts for this tag."