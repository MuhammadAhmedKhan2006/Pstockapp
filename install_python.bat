@echo off
echo ===================================
echo Python Installation Check
echo ===================================
echo.

echo Checking for Python installation...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    echo.
    echo Please follow these steps:
    echo 1. Go to https://www.python.org/downloads/
    echo 2. Click "Download Python" (latest version)
    echo 3. Run the installer
    echo 4. IMPORTANT: Check "Add Python to PATH" during installation
    echo 5. Click "Install Now"
    echo 6. Wait for installation to complete
    echo 7. Click "Close"
    echo.
    echo After installing Python, run this script again.
    echo.
    start https://www.python.org/downloads/
    pause
    exit
)

echo Python is installed!
echo.
echo Now installing required packages...
python -m pip install --upgrade pip
python -m pip install streamlit
python -m pip install pandas
python -m pip install yfinance
python -m pip install requests
python -m pip install python-dotenv
python -m pip install schedule
python -m pip install plyer
python -m pip install kivy

echo.
echo Creating .env file...
(
echo EMAIL_USER=test@gmail.com
echo EMAIL_PASSWORD=test123
echo STREAMLIT_URL=http://localhost:8501
echo ALERT_PHONE_NUMBER=+1234567890
echo PSX_API_KEY=test
) > .env

echo.
echo Starting the application...
echo The web application will open in your browser...
start http://localhost:8501
python -m streamlit run app.py

pause 