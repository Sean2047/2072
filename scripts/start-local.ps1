param(
    [switch]$OpenBrowser
)

$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

# Kill any process listening on port 4321
$lines = netstat -ano | Select-String ":4321"
if ($lines) {
    foreach ($l in $lines) {
        $parts = ($l.Line -split '\s+') | Where-Object { $_ -ne '' }
        $pid = $parts[-1]
        try {
            Stop-Process -Id $pid -Force -ErrorAction Stop
            Write-Output "Killed PID $pid"
        } catch {
            Write-Output "Failed to kill PID $pid: $_"
        }
    }
} else {
    Write-Output "No process on port 4321"
}

# Set environment variables used by the Astro site
$env:DATA_DIR = Join-Path $RepoRoot "website_prototype\site"
$env:ASTRO_BASE = '/'

# Start the dev server in a new PowerShell window so this script returns immediately
Start-Process -FilePath powershell -ArgumentList "-NoExit","-Command","npm --prefix website run dev -- --host 127.0.0.1" -WorkingDirectory $RepoRoot

# Optionally open browser
Start-Sleep -Seconds 2
if ($OpenBrowser) {
    Start-Process "http://127.0.0.1:4321/"
}

Write-Output "Dev server started (check the new PowerShell window). Use -OpenBrowser to open the site." 
