@echo off
echo ===================================
echo PSX Stock Monitor - Starting Application
echo ===================================
echo.

echo Installing required packages...
python -m pip install --upgrade pip
python -m pip install streamlit pandas yfinance requests python-dotenv schedule plyer kivy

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

cd "C:\Users\LAPTOP LAB\Desktop\sir wasiq project 2"
python -m pip install streamlit pandas yfinance requests python-dotenv schedule plyer kivy
python -m streamlit run app.py 