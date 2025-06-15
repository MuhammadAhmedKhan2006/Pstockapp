@echo off
echo ===================================
echo PSX Stock Monitor - Simple Setup
echo ===================================
echo.

echo Step 1: Installing Python packages...
py -m pip install --upgrade pip
py -m pip install streamlit
py -m pip install pandas
py -m pip install yfinance
py -m pip install requests
py -m pip install python-dotenv
py -m pip install schedule
py -m pip install plyer
py -m pip install kivy

echo.
echo Step 2: Creating .env file...
(
echo EMAIL_USER=test@gmail.com
echo EMAIL_PASSWORD=test123
echo STREAMLIT_URL=http://localhost:8501
echo ALERT_PHONE_NUMBER=+1234567890
echo PSX_API_KEY=test
) > .env

echo.
echo Step 3: Starting the application...
echo The web application will open in your browser...
start http://localhost:8501
py -m streamlit run app.py

pause 