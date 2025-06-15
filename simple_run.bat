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

echo Step 3: Starting the application...
echo The web application will open in your browser...
start http://localhost:8501
py -m streamlit run app.py

pause 