@echo off

echo Building TermiNote...

py -m PyInstaller --clean --noconfirm TermiNote.spec

if %ERRORLEVEL% NEQ 0 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Build completed!
echo Output: dist\TermiNote

pause

