@echo off
setlocal enabledelayedexpansion

:: Obtener la IP local
for /f "tokens=2 del tunnel=:" %%a in ('ipconfig ^| findstr "IPv4" ^| findstr "192.168. 10."') do (
    set IP=%%a
    set IP=!IP: =!
)

if "%IP%"=="" (
    for /f "tokens=2 del tunnel=:" %%a in ('ipconfig ^| findstr "IPv4"') do (
        set IP=%%a
        set IP=!IP: =!
        goto :found
    )
)

:found
echo ==========================================
echo    SERVIDOR DE TRANSFERENCIA INICIADO
echo ==========================================
echo.
echo 1. Asegúrate de que tu iPhone/iPad esté en la misma red Wi-Fi.
echo 2. Escanea este código QR o entra a la dirección:
echo.
echo    http://%IP%:8000
echo.
echo ==========================================
echo.
python main.py
pause
