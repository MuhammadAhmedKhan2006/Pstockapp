# Stock Trading Monitor

A real-time stock monitoring system with break-even calculations and alerts.

## Features

- Real-time stock price monitoring
- Break-even price calculations
- Broker fee calculations (percentage or fixed amount)
- Email alerts when break-even is reached
- Mobile app for notifications and calls

## Setup

1. Install Python 3.8 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. **Manually create a `.env` file** in the project root with your email credentials and other configurations:
   ```
   EMAIL_USER=your-email@gmail.com
   EMAIL_PASSWORD=your-app-specific-password
   STREAMLIT_URL=http://localhost:8501
   ALERT_PHONE_NUMBER=+1234567890
   PSX_API_KEY=test
   ```

   Note: For Gmail, you'll need to use an App Password. Generate one in your Google Account settings.

## Security Notice
**IMPORTANT:**
- Before running the application, open the `.env` file and enter your own email and password (or app password).
- Never share your real credentials with others or include them in shared code.

## Running the Application

### Web Application

1. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```

2. Open your browser and navigate to the URL shown in the terminal (usually http://localhost:8501)

### Mobile App

1. Run the mobile app:
   ```bash
   python mobile_app.py
   ```

2. The app will start monitoring for alerts and will show notifications when break-even is reached.

## Usage

1. In the web application:
   - Enter the stock symbol
   - Input purchase price and quantity
   - Choose broker fee type (percentage or fixed amount)
   - Enter your email for alerts
   - Click "Add Stock" to start monitoring

2. The system will:
   - Monitor stock prices in real-time
   - Calculate break-even prices
   - Send email alerts when break-even is reached
   - Show notifications in the mobile app

## Notes

- The web application updates stock prices every minute
- Email alerts are sent when the current price reaches or exceeds the break-even price
- The mobile app checks for new alerts every minute
- Make sure to keep the application running for continuous monitoring 

# Sidebar
with st.sidebar:
    st.title("📈 PSX Monitor")
    st.markdown("---")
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
        body, .stApp { background-color: #181818 !important; color: #fff !important; }
        .stButton>button { background-color: #4CAF50; color: white; }
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>select { background-color: #222; color: #fff; }
        .stRadio>div { color: #fff; }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <style>
        body, .stApp { background-color: #fff !important; color: #000 !important; }
        .stButton>button { background-color: #1976D2; color: white; }
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>select { background-color: #f5f5f5; color: #000; }
        .stRadio>div { color: #000; }
    </style>
    """, unsafe_allow_html=True)

# --- Add this for price history and chart ---
if 'price_history' not in st.session_state:
    st.session_state.price_history = {}

# When you fetch or update stock prices, do:
for symbol, data in st.session_state.stock_data.items():
    if symbol not in st.session_state.price_history:
        st.session_state.price_history[symbol] = []
    st.session_state.price_history[symbol].append({
        'timestamp': datetime.now(),
        'price': data['current_price']
    })
    # Keep only the last 20 prices
    st.session_state.price_history[symbol] = st.session_state.price_history[symbol][-20:]

# --- Display monitored stocks and chart ---
st.subheader("Monitored Stocks")
for symbol, data in st.session_state.stock_data.items():
    st.markdown(f"### {symbol}")
    # Show price history chart
    df_history = pd.DataFrame(st.session_state.price_history[symbol])
    if not df_history.empty:
        st.line_chart(df_history.set_index('timestamp')['price'])
    # Show other info as before... 