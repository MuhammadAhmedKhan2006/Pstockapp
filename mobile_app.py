from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
import requests
import webbrowser
from plyer import notification
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set window color
Window.clearcolor = (0.1, 0.1, 0.1, 1)

class StockAlertApp(App):
    def build(self):
        # Main layout
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Add background color
        with self.layout.canvas.before:
            Color(0.1, 0.1, 0.1, 1)
            self.rect = Rectangle(size=self.layout.size, pos=self.layout.pos)
        
        # Title
        self.title_label = Label(
            text='PSX Stock Monitor',
            size_hint_y=0.2,
            font_size='24sp',
            color=(1, 1, 1, 1)
        )
        self.layout.add_widget(self.title_label)
        
        # Status label with custom styling
        self.status_label = Label(
            text='Waiting for PSX alerts...',
            size_hint_y=0.2,
            font_size='18sp',
            color=(0.7, 0.7, 0.7, 1)
        )
        self.layout.add_widget(self.status_label)
        
        # Scroll view for alerts
        scroll_view = ScrollView(size_hint=(1, 0.4))
        self.alerts_layout = GridLayout(cols=1, spacing=10, size_hint_y=None)
        self.alerts_layout.bind(minimum_height=self.alerts_layout.setter('height'))
        scroll_view.add_widget(self.alerts_layout)
        self.layout.add_widget(scroll_view)
        
        # Call button with custom styling
        self.call_button = Button(
            text='Make Call',
            size_hint_y=0.15,
            disabled=True,
            background_color=(0.2, 0.8, 0.2, 1),
            background_normal='',
            font_size='20sp'
        )
        self.call_button.bind(on_press=self.make_call)
        self.layout.add_widget(self.call_button)
        
        # End Call button with custom styling
        self.end_call_button = Button(
            text='End Call',
            size_hint_y=0.15,
            disabled=True,
            background_color=(0.8, 0.2, 0.2, 1),
            background_normal='',
            font_size='20sp'
        )
        self.end_call_button.bind(on_press=self.end_call)
        self.layout.add_widget(self.end_call_button)
        
        # Start checking for alerts
        Clock.schedule_interval(self.check_alerts, 30)  # Check every 30 seconds
        
        return self.layout
    
    def check_alerts(self, dt):
        try:
            # Get the Streamlit app URL from environment variable
            streamlit_url = os.getenv('STREAMLIT_URL', 'http://localhost:8501')
            response = requests.get(f'{streamlit_url}/_stcore/stream')
            
            if response.status_code == 200:
                alerts = response.json()
                if alerts and len(alerts) > 0:
                    latest_alert = alerts[-1]
                    self.show_notification(latest_alert)
                    self.add_alert_to_layout(latest_alert)
                    self.call_button.disabled = False
        except Exception as e:
            self.status_label.text = f'Error checking alerts: {str(e)}'
    
    def add_alert_to_layout(self, alert):
        alert_label = Label(
            text=f"{alert['timestamp']}: {alert['message']}",
            size_hint_y=None,
            height=50,
            color=(1, 1, 1, 1),
            text_size=(self.layout.width - 40, None),
            halign='left',
            valign='middle'
        )
        self.alerts_layout.add_widget(alert_label)
    
    def show_notification(self, alert):
        notification.notify(
            title=f'PSX Alert: {alert["symbol"]}',
            message=alert['message'],
            app_icon=None,
            timeout=10,
        )
        self.status_label.text = alert['message']
    
    def make_call(self, instance):
        try:
            # Get the phone number from environment variable
            phone_number = os.getenv('ALERT_PHONE_NUMBER', '+1234567890')
            
            # Try WhatsApp first
            whatsapp_url = f'whatsapp://send?phone={phone_number}'
            webbrowser.open(whatsapp_url)
            
            # If WhatsApp fails, try regular call
            if not self.is_whatsapp_available():
                webbrowser.open(f'tel:{phone_number}')
            
            self.call_button.disabled = True
            self.end_call_button.disabled = False
            self.status_label.text = 'Call in progress...'
        except Exception as e:
            self.status_label.text = f'Error making call: {str(e)}'
    
    def end_call(self, instance):
        try:
            # This is a placeholder for actual call ending logic
            # In a real app, you would need to implement platform-specific call ending
            self.status_label.text = 'Call ended'
            self.end_call_button.disabled = True
            self.call_button.disabled = False
        except Exception as e:
            self.status_label.text = f'Error ending call: {str(e)}'
    
    def is_whatsapp_available(self):
        # This is a placeholder for checking if WhatsApp is available
        # In a real app, you would need to implement platform-specific checks
        return True

if __name__ == '__main__':
    StockAlertApp().run() 