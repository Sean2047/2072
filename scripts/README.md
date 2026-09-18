Start scripts for local development

PowerShell (recommended):

Run from PowerShell (unrestricted or allow script execution):

    .\scripts\start-local.ps1 -OpenBrowser

This will:
- kill any process listening on port 4321,
- set `DATA_DIR` and `ASTRO_BASE` for the site,
- start the Astro dev server bound to `127.0.0.1`, and
- optionally open `http://127.0.0.1:4321/` in your default browser.

Batch (Windows):

    .\scripts\start-local.bat

Notes:
- If your PowerShell execution policy blocks scripts, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (requires admin) or run the batch file instead.
- The scripts start the dev server in a new terminal window so you can continue working in the current shell.
