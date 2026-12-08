# Copy the agents and the /sdlc command into a project folder (default: current) or your user config (-User).
param([string]$Project = ".", [switch]$User)
$here = Split-Path -Parent $PSScriptRoot
if ($User) { $dest = Join-Path $HOME ".claude" } else { $dest = Join-Path $Project ".claude" }
New-Item -ItemType Directory -Force (Join-Path $dest "agents"), (Join-Path $dest "commands") | Out-Null
Copy-Item (Join-Path $here "agents\*.md") (Join-Path $dest "agents")
Copy-Item (Join-Path $here "commands\*.md") (Join-Path $dest "commands")
if (-not $User) {
  $t = Join-Path $Project "templates"; New-Item -ItemType Directory -Force $t | Out-Null
  Get-ChildItem (Join-Path $here "templates\*.md") | ForEach-Object { $d = Join-Path $t $_.Name; if (-not (Test-Path $d)) { Copy-Item $_.FullName $d } }
}
Write-Host "Installed 7 agents and /sdlc into $dest"
