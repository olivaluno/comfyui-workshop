@echo off
rem Finds a Python on this computer and starts download_models.py.
setlocal
cd /d "%~dp0"
set "PY="
for /d %%D in ("%USERPROFILE%\ComfyUI-Installs\*") do if exist "%%D\standalone-env\python.exe" set "PY=%%D\standalone-env\python.exe"
for /d %%D in ("%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Installs\*") do if exist "%%D\standalone-env\python.exe" set "PY=%%D\standalone-env\python.exe"
if not defined PY if exist "%USERPROFILE%\Documents\ComfyUI\.venv\Scripts\python.exe" set "PY=%USERPROFILE%\Documents\ComfyUI\.venv\Scripts\python.exe"
if defined PY goto run
py -3 --version >nul 2>&1
if not errorlevel 1 goto launcher
echo No Python found. Install ComfyUI Desktop and open it once, then try again.
goto end
:launcher
py -3 download_models.py %*
goto end
:run
"%PY%" download_models.py %*
:end
echo.
pause
