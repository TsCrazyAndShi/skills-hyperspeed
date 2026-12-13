@echo off
rem Double-click launcher for install.py: uses the Python launcher, or python if the launcher is missing.
where py >nul 2>nul
if %errorlevel%==0 (py -3 "%~dp0install.py") else (python "%~dp0install.py")
pause
