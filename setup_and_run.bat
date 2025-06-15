@echo off
echo ===================================
echo PSX Stock Monitor Setup and Run
echo ===================================
echo.

echo Step 1: Checking Python installation...
python check_python.py
if errorlevel 1 (
    echo Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit
)

echo.
echo Step 2: Installing required packages...
python -m pip install --upgrade pip
pip install streamlit==1.32.0
pip install pandas==2.2.1
pip install yfinance==0.2.36
pip install requests==2.31.0
pip install python-dotenv==1.1.0
pip install schedule==1.2.1
pip install plyer==2.1.0
pip install psx-data-reader==0.0.3
pip install websocket-client==1.7.0
pip install kivy==2.2.1

echo.
echo Step 3: Creating .env file...
(
echo # Email configuration for alerts
echo EMAIL_USER=your-email@gmail.com
echo EMAIL_PASSWORD=your-app-specific-password
echo.
echo # Streamlit app URL (for mobile app)
echo STREAMLIT_URL=http://localhost:8501
echo.
echo # Phone number for alerts (for mobile app)
echo ALERT_PHONE_NUMBER=+1234567890
echo.
echo # PSX API configuration
echo PSX_API_KEY=your-psx-api-key
) > .env

echo.
echo Step 4: Testing setup...
python test_setup.py

echo.
echo Step 5: Starting applications...
echo Starting web application...
start cmd /k "streamlit run app.py"
timeout /t 5
echo Starting mobile app...
start cmd /k "python mobile_app.py"

echo.
echo ===================================
echo Setup and launch complete!
echo.
echo The web application should open in your browser at http://localhost:8501
echo If it doesn't open automatically, please open it manually.
echo.
echo IMPORTANT: Please edit the .env file with your actual email and phone number!
echo ===================================
echo.
pause 