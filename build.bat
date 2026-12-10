@echo off

echo Building Address Book...

py -m PyInstaller --clean --noconfirm AddressBook.spec

if %ERRORLEVEL% NEQ 0 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Build completed!
echo Output: dist\AddressBook

pause

