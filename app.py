import streamlit as st
import pandas as pd
from datetime import datetime
import time
import threading
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
import requests
import json

# Load environment variables
load_dotenv()

# Set page config
st.set_page_config(
    page_title="PSX Stock Monitor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state variables
if 'stock_data' not in st.session_state:
    st.session_state.stock_data = {}
if 'alerts' not in st.session_state:
    st.session_state.alerts = []
if 'theme' not in st.session_state:
    st.session_state.theme = 'dark'

# PSX API configuration
PSX_API_URL = "https://api.psx.com.pk/v1"  # Replace with actual PSX API endpoint
PSX_SYMBOLS = ["OGDC", "PPL", "HBL"]  # Example PSX symbols

# Function to fetch PSX stock data
def fetch_psx_data(symbol):
    try:
        # Replace with actual PSX API call
        response = requests.get(f"{PSX_API_URL}/stocks/{symbol}")
        if response.status_code == 200:
            data = response.json()
            return float(data['current_price'])
        return None
    except Exception as e:
        st.error(f"Error fetching PSX data for {symbol}: {str(e)}")
        return None

# Function to calculate total cost and break-even
def calculate_costs(purchase_price, quantity, broker_fee_percent=None, broker_fee_fixed=None, profit_target=None):
    # Initial purchase cost
    total_cost = purchase_price * quantity
    
    # Calculate broker fees (both percentage and fixed)
    broker_fee_percent_amount = total_cost * (broker_fee_percent / 100) if broker_fee_percent else 0
    broker_fee_fixed_amount = broker_fee_fixed * quantity if broker_fee_fixed else 0
    total_broker_fee = broker_fee_percent_amount + broker_fee_fixed_amount
    
    # Calculate taxes (0.1% on both buy and sell)
    buy_tax = total_cost * 0.001
    sell_tax = total_cost * 0.001  # Assuming same price for calculation
    total_tax = buy_tax + sell_tax
    
    # Total fees
    total_fees = total_broker_fee + total_tax
    
    # Break-even price per share
    break_even_price = (total_cost + total_fees) / quantity
    
    # Target price with profit
    target_price = break_even_price + profit_target if profit_target else break_even_price
    
    return {
        'total_cost': total_cost,
        'broker_fee_percent': broker_fee_percent_amount,
        'broker_fee_fixed': broker_fee_fixed_amount,
        'total_broker_fee': total_broker_fee,
        'buy_tax': buy_tax,
        'sell_tax': sell_tax,
        'total_tax': total_tax,
        'total_fees': total_fees,
        'break_even_price': break_even_price,
        'target_price': target_price
    }

# Function to send email alert
def send_email_alert(recipient_email, subject, message):
    try:
        sender_email = os.getenv('EMAIL_USER')
        sender_password = os.getenv('EMAIL_PASSWORD')
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(message, 'plain'))
        
        server = smtplib.SMTP('sptmt.gmail.com', 597)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        st.error(f"Error sending email: {str(e)}")
        return False

# Function to monitor stocks
def monitor_stocks():
    while True:
        for symbol in st.session_state.stock_data:
            current_price = fetch_psx_data(symbol)
            if current_price:
                st.session_state.stock_data[symbol]['current_price'] = current_price
                
                # Check for break-even or profit targets
                if current_price >= st.session_state.stock_data[symbol]['target_price']:
                    alert_message = f"Alert: {symbol} has reached target price of {st.session_state.stock_data[symbol]['target_price']:.2f}"
                    if st.session_state.stock_data[symbol].get('email'):
                        send_email_alert(
                            st.session_state.stock_data[symbol]['email'],
                            f"Stock Alert: {symbol}",
                            alert_message
                        )
                    st.session_state.alerts.append({
                        'timestamp': datetime.now(),
                        'message': alert_message,
                        'symbol': symbol,
                        'current_price': current_price
                    })
        
        time.sleep(30)  # Check every 30 seconds

# Start monitoring thread
monitor_thread = threading.Thread(target=monitor_stocks, daemon=True)
monitor_thread.start()

# Sidebar
with st.sidebar:
    st.title("📈 PSX Monitor")
    st.markdown("---")
    
    # Theme selector
    theme = st.radio("Theme", ["Dark", "Light"], index=0)
    st.session_state.theme = theme.lower()
    st.markdown("---")
    st.markdown("### Quick Stats")
    st.metric("Monitored Stocks", len(st.session_state.stock_data))
    st.metric("Active Alerts", len(st.session_state.alerts))

# Inject CSS based on theme
if st.session_state.theme == "dark":
    st.markdown("""
    <style>
        .main { background-color: #1E1E1E; color: #FFFFFF; }
        .stButton>button { background-color: #4CAF50; color: white; border-radius: 5px; padding: 10px 20px; font-size: 16px; border: none; transition: all 0.3s ease; }
        .stButton>button:hover { background-color: #45a049; transform: scale(1.05); }
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>select { background-color: #2D2D2D; color: white; border: 1px solid #4CAF50; }
        .stRadio>div { color: white; }
        .stAlert { background-color: #2D2D2D; color: white; }
        .stock-card { background-color: #2D2D2D; border-radius: 10px; padding: 20px; margin: 10px 0; border: 1px solid #4CAF50; }
        .metric-card { background-color: #1E1E1E; border-radius: 5px; padding: 10px; margin: 5px 0; border: 1px solid #4CAF50; }
        .alert-card { background-color: #2D2D2D; border-radius: 5px; padding: 10px; margin: 5px 0; border-left: 4px solid #4CAF50; }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
        .main { background-color: #FFFFFF; color: #000000; }
        .stButton>button { background-color: #1976D2; color: white; border-radius: 5px; padding: 10px 20px; font-size: 16px; border: none; transition: all 0.3s ease; }
        .stButton>button:hover { background-color: #1565C0; transform: scale(1.05); }
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>select { background-color: #F5F5F5; color: #000; border: 1px solid #1976D2; }
        .stRadio>div { color: #000; }
        .stAlert { background-color: #F5F5F5; color: #000; }
        .stock-card { background-color: #F5F5F5; border-radius: 10px; padding: 20px; margin: 10px 0; border: 1px solid #1976D2; }
        .metric-card { background-color: #FFFFFF; border-radius: 5px; padding: 10px; margin: 5px 0; border: 1px solid #1976D2; }
        .alert-card { background-color: #FFF3E0; border-radius: 5px; padding: 10px; margin: 5px 0; border-left: 4px solid #1976D2; }
    </style>
    """, unsafe_allow_html=True)

# Main content
st.title("PSX Stock Trading Monitor")

# Input form
with st.form("stock_input_form"):
    st.subheader("Add Stock to Monitor")
    
    col1, col2 = st.columns(2)
    with col1:
        symbol = st.selectbox("Select PSX Symbol", PSX_SYMBOLS)
        purchase_price = st.number_input("Purchase Price per Share (Rs.)", min_value=0.0)
    with col2:
        quantity = st.number_input("Quantity of Shares", min_value=1)
        profit_target = st.number_input("Target Profit per Share (Rs.)", min_value=0.0)
    
    st.subheader("Broker Fees")
    col3, col4 = st.columns(2)
    with col3:
        broker_fee_percent = st.number_input("Broker Fee Percentage", min_value=0.0, value=0.0)
    with col4:
        broker_fee_fixed = st.number_input("Broker Fee per Share (Rs.)", min_value=0.0, value=0.0)
    
    email = st.text_input("Email for Alerts")
    
    submit_button = st.form_submit_button("Add Stock")

if submit_button:
    if symbol and purchase_price and quantity:
        calculations = calculate_costs(
            purchase_price, 
            quantity, 
            broker_fee_percent, 
            broker_fee_fixed,
            profit_target
        )
        # Initialize price history for the stock
        if 'price_history' not in st.session_state.stock_data.get(symbol, {}):
            st.session_state.stock_data[symbol] = {
                'purchase_price': purchase_price,
                'quantity': quantity,
                'current_price': fetch_psx_data(symbol),
                'break_even_price': calculations['break_even_price'],
                'target_price': calculations['target_price'],
                'email': email,
                'calculations': calculations,
                'price_history': []
            }
        st.success(f"Added {symbol} to monitoring list")

# Display monitored stocks
st.subheader("Monitored Stocks")
for symbol, data in st.session_state.stock_data.items():
    with st.container():
        # Update price history
        if 'price_history' in data:
            data['price_history'].append({
                'timestamp': datetime.now(),
                'price': data['current_price']
            })
            # Keep only the last 20 prices for the chart
            data['price_history'] = data['price_history'][-20:]
            # Prepare data for chart
            df_history = pd.DataFrame(data['price_history'])
            if not df_history.empty:
                st.line_chart(df_history.set_index('timestamp')['price'], height=150, use_container_width=True)
        st.markdown(f"""
        <div class="stock-card">
            <h3>{symbol}</h3>
            <div class="metric-card">
                <p>Purchase Price: Rs. {data['purchase_price']:.2f}</p>
                <p>Quantity: {data['quantity']}</p>
                <p>Current Price: Rs. {data['current_price']:.2f}</p>
                <p>Break-even Price: Rs. {data['break_even_price']:.2f}</p>
                <p>Target Price: Rs. {data['target_price']:.2f}</p>
            </div>
            <div class="metric-card">
                <h4>Detailed Calculations:</h4>
                <p>Total Cost: Rs. {data['calculations']['total_cost']:.2f}</p>
                <p>Broker Fee (Percentage): Rs. {data['calculations']['broker_fee_percent']:.2f}</p>
                <p>Broker Fee (Fixed): Rs. {data['calculations']['broker_fee_fixed']:.2f}</p>
                <p>Total Broker Fee: Rs. {data['calculations']['total_broker_fee']:.2f}</p>
                <p>Buy Tax: Rs. {data['calculations']['buy_tax']:.2f}</p>
                <p>Sell Tax: Rs. {data['calculations']['sell_tax']:.2f}</p>
                <p>Total Tax: Rs. {data['calculations']['total_tax']:.2f}</p>
                <p>Total Fees: Rs. {data['calculations']['total_fees']:.2f}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Display alerts
st.subheader("Alerts")
for alert in st.session_state.alerts:
    st.markdown(f"""
    <div class="alert-card">
        <p><strong>{alert['timestamp']}</strong>: {alert['message']}</p>
    </div>
    """, unsafe_allow_html=True)

# API endpoint for mobile app
@st.cache_data(ttl=30)
def get_alerts():
    return st.session_state.alerts

# Add API endpoint for mobile app
st.json(get_alerts()) 