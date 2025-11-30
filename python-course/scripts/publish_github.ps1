param(
    [string]$RemoteUrl = ''
)

# Initialize git and push to given remote
$root = Resolve-Path "..\"
Set-Location $root.ProviderPath

if (-not (Get-Command git -ErrorAction SilentlyContinue)){
    Write-Error "Git not found on PATH. Install Git before running this script."
    exit 1
}

if (-not (Test-Path .git)){
    Write-Host "Initializing a new Git repository"
    git init
    git branch -M main
}

# Add everything and commit
git add -A
$hasChanges = git status --porcelain
if ($hasChanges -ne ''){
    git commit -m "Initial commit: Filled python-course scaffold and lessons"
} else {
    Write-Host "No local changes to commit."
}

# Ask for remote if not provided
if ($RemoteUrl -eq ''){
    $RemoteUrl = Read-Host 'Remote URL (e.g. git@github.com:youruser/python-course.git)' 
}

if ($RemoteUrl -eq ''){ Write-Error 'No remote provided — aborting'; exit 1 }

# Add remote if not present
$existing = git remote
if ($existing -notcontains 'origin'){
    git remote add origin $RemoteUrl
}

Write-Host "Pushing to remote $RemoteUrl (main branch)"
git push -u origin main
if ($LASTEXITCODE -ne 0){ Write-Error "Failed to push to remote. Confirm credentials or remote URL."; exit 1 }

Write-Host "Repo pushed. You can now create a GitHub release tag to trigger CI or use scripts/create_release_tag.ps1."