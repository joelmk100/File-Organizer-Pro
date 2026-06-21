@echo off
title FileOrganizerPro
echo ====================================
echo    FileOrganizerPro v1.0.0
echo    Copyright © Votre Compagnie 2026
echo ====================================
echo.
echo Démarrage de l'application...
echo.

cd /d "%~dp0"
start /b "" python main.py

if errorlevel 1 (
    echo.
    echo [ERREUR] Python n'est pas installe
    echo Veuillez installer Python depuis https://python.org
    echo.
    pause
)
