@echo off
REM Hospital Management System - Setup Script
REM Created for easy project setup and execution

echo ================================================
echo  Hospital Management System
echo  Project Setup Script
echo ================================================

REM Navigate to the project directory
cd /d "C:\Users\DELL\Desktop\project\Hospital Management\OMCS"

REM Activate the virtual environment
echo Activating virtual environment...
call env\Scripts\activate.bat

REM Install dependencies (in case they're missing)
echo Installing dependencies...
pip install -r requirements.txt

REM Apply any database migrations
echo Applying database migrations...
python manage.py migrate

REM Create superuser if needed
echo Creating/Updating superuser account...
python create_admin.py

echo.
echo Setup complete!
echo To start the server, run 'start_server.bat'
echo ================================================

pause