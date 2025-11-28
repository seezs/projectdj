@echo off
echo ========================================
echo    ЗАПУСК ИНТЕРНЕТ-МАГАЗИНА
echo ========================================

echo 1. Активация виртуального окружения...
call .venv\Scripts\activate

echo 2. Запуск Django сервера...
echo Сервер запускается на http://127.0.0.1:8000
echo Для остановки нажмите Ctrl+C
echo.

python manage.py runserver

pause