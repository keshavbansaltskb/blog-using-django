@echo off
cd /d %~dp0
call venv\Scripts\activate

set PORT=8000

:checkport
netstat -ano | findstr :%PORT% >nul
if %errorlevel%==0 (
    set /a PORT+=1
    goto checkport
)

echo Running server on port %PORT%
python manage.py runserver %PORT%

pause