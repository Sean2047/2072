@echo off
rem Start the 2072 local site bound to 127.0.0.1:4321
cd /d %~dp0\..
set DATA_DIR=%~dp0\..\website_prototype\site
set ASTRO_BASE=/
start "" powershell -NoExit -Command "npm --prefix website run dev -- --host 127.0.0.1"
timeout /t 2 >nul
start "" "http://127.0.0.1:4321/"
