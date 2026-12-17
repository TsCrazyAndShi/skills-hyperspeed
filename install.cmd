@echo off
rem Double-click launcher for install.py. Finds Python 3 on PATH, then in its usual install folders.
setlocal
set "PY="
rem Run each candidate: the Microsoft Store "python" stub is on PATH but fails here.
for %%P in ("py -3" python3 python) do if not defined PY (%%~P -c "import sys; assert sys.version_info.major == 3" >nul 2>nul && set "PY=%%~P")
if not defined PY for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*" "%ProgramFiles%\Python3*" "%ProgramFiles(x86)%\Python3*" "C:\Python3*" "%USERPROFILE%\anaconda3" "%USERPROFILE%\miniconda3") do if exist "%%~D\python.exe" set PY="%%~D\python.exe"
if not defined PY (
  echo Python 3 was not found. Install it from https://www.python.org/downloads/ and run this again.
  pause
  exit /b 1
)
echo Using %PY%
%PY% "%~dp0install.py"
pause
