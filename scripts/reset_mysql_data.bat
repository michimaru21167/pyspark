@echo off
setlocal

echo [reset-mysql] WARNING:
echo Please stop the MySQL container before running this script.
echo If it is still running, data deletion may fail or cause corruption.
echo.

echo [reset-mysql] removing mysql data folder...

if exist ..\mysql\data (
    rmdir /s /q ..\mysql\data
    echo [reset-mysql] mysql data deleted
) else (
    echo [reset-mysql] mysql data not found
)

echo [reset-mysql] recreating mysql data folder...

mkdir ..\mysql\data

echo [reset-mysql] done
pause
