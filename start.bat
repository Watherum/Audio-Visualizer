@echo off
echo Checking dependencies...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ERROR: Python not found.
        echo Install it from https://www.python.org/downloads/
        pause
        exit /b 1
    )
    set PYTHON=py
) else (
    set PYTHON=python
)

%PYTHON% -m pip install sounddevice websockets numpy --quiet --exists-action i

echo.
%PYTHON% server.py
