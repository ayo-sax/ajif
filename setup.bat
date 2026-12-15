@echo off
echo Setting up AJIF (this takes a few minutes the first time)...
python -m venv venv
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations loans
python manage.py migrate
echo.
echo Now create your admin login (you will use it to see applications).
python manage.py createsuperuser
echo.
echo Setup finished. Now double-click run.bat
pause
