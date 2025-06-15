@echo off
echo ===================================
echo PSX Stock Monitor - Starting Application
echo ===================================
echo.

echo Installing required packages...
python -m pip install --upgrade pip
python -m pip install streamlit pandas yfinance requests python-dotenv schedule plyer kivy

echo.
echo Starting the application...
echo The web application will open in your browser...
start http://localhost:8501
python -m streamlit run app.py

pause 

cd "C:\Users\LAPTOP LAB\Desktop\sir wasiq project 2"
python -m pip install streamlit pandas yfinance requests python-dotenv schedule plyer kivy
python -m streamlit run app.py 