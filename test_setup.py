import os
from dotenv import load_dotenv
import streamlit as st
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def test_environment():
    print("Testing environment setup...")
    load_dotenv()
    
    # Check environment variables
    required_vars = ['EMAIL_USER', 'EMAIL_PASSWORD', 'STREAMLIT_URL', 'ALERT_PHONE_NUMBER']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        return False
    
    print("✅ Environment variables loaded")
    return True

def test_email():
    print("\nTesting email configuration...")
    try:
        sender_email = os.getenv('EMAIL_USER')
        sender_password = os.getenv('EMAIL_PASSWORD')
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = sender_email
        msg['Subject'] = "Test Email"
        msg.attach(MIMEText("This is a test email from PSX Stock Monitor"))
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        
        print("✅ Email configuration working")
        return True
    except Exception as e:
        print(f"❌ Email configuration error: {str(e)}")
        return False

def test_streamlit():
    print("\nTesting Streamlit setup...")
    try:
        # Try to import streamlit
        import streamlit
        print("✅ Streamlit installed")
        return True
    except ImportError:
        print("❌ Streamlit not installed")
        return False

def test_psx_api():
    print("\nTesting PSX API connection...")
    try:
        # Replace with actual PSX API endpoint
        response = requests.get("https://api.psx.com.pk/v1/stocks/OGDC")
        if response.status_code == 200:
            print("✅ PSX API connection successful")
            return True
        else:
            print(f"❌ PSX API connection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ PSX API connection error: {str(e)}")
        return False

def main():
    print("Starting PSX Stock Monitor Setup Test...\n")
    
    tests = [
        ("Environment Setup", test_environment),
        ("Email Configuration", test_email),
        ("Streamlit Setup", test_streamlit),
        ("PSX API Connection", test_psx_api)
    ]
    
    all_passed = True
    for test_name, test_func in tests:
        print(f"\nRunning {test_name}...")
        if not test_func():
            all_passed = False
    
    print("\nTest Summary:")
    if all_passed:
        print("✅ All tests passed! You can now run the application.")
        print("\nTo start the web application:")
        print("1. Open a terminal and run: streamlit run app.py")
        print("\nTo start the mobile app:")
        print("1. Open another terminal and run: python mobile_app.py")
    else:
        print("❌ Some tests failed. Please fix the issues before running the application.")

if __name__ == "__main__":
    main() 