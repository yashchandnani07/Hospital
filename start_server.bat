@echo off
REM Hospital Management System - Server Start Script
REM Created for easy project setup and execution

echo ================================================
echo  Hospital Management System
echo  Starting Development Server...
echo ================================================

REM Navigate to the project directory
cd /d "C:\Users\DELL\Desktop\project\Hospital Management\OMCS"

REM Activate the virtual environment
echo Activating virtual environment...
call env\Scripts\activate.bat

REM Start the Django development server
echo Starting Django server on http://127.0.0.1:8000/
python manage.py runserver

pause