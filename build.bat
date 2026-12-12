@echo off

echo Building TermiNotes...

py -m PyInstaller --clean --noconfirm TermiNotes.spec

if %ERRORLEVEL% NEQ 0 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Build completed!
echo Output: dist\TermiNotes

pause

