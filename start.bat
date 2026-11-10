@echo off
title SitRun - Generateur GPX Strava
echo ========================================================
echo       Demarrage de SitRun (Simulateur de Course)
echo ========================================================
echo.

where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Lancement via Python...
    python server.py
    goto end
)

where node >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Lancement via Node.js...
    node server.js
    goto end
)

echo Ouverture directe de index.html dans votre navigateur...
start index.html

:end
pause
