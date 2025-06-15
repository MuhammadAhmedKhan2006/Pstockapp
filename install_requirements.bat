@echo off
echo Installing Python packages...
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
echo Installation complete!
pause 