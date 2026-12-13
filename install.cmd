@echo off
rem Copies every skill in skills\ into the personal skill folders agents read:
rem %USERPROFILE%\.claude\skills (Claude Code) and %USERPROFILE%\.agents\skills (Codex, Gemini CLI, Copilot CLI and others).
for %%T in ("%USERPROFILE%\.claude\skills" "%USERPROFILE%\.agents\skills") do (
  for /d %%D in ("%~dp0skills\*") do (
    robocopy "%%D" "%%~T\%%~nxD" /MIR /NJH /NJS /NFL /NDL /NP >nul
    if errorlevel 8 (echo FAILED %%~nxD & exit /b 1)
    echo installed %%~nxD to %%~T
  )
)
