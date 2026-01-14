import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, 
                            QLineEdit, QVBoxLayout, QHBoxLayout, QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
import datetime


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.label1 = QLabel("WeatherAPP by Naade", self)
        self.button1 = QPushButton("Get info", self)
        self.input = QLineEdit(self)
        self.weather_info = QLabel(self)
        self.weather_emoji = QLabel(self)
        self.temperature = QLabel(self)
        self.city_name = QLabel(self)
        self.time_label = QLabel(self)
        self.arrow_label = QLabel(self)
        self.shadow0 = QGraphicsDropShadowEffect(self)
        self.shadow1 = QGraphicsDropShadowEffect(self)
        self.shadow2 = QGraphicsDropShadowEffect(self)


        self.initUI()


    def initUI(self):
        self.setWindowTitle("WeatherAPP by Naade")
        self.setWindowIcon(QIcon("Screenshot 2026-01-12 182124.png"))

        vbox = QVBoxLayout()
        vbox.addWidget(self.label1)
        vbox.addWidget(self.input)
        vbox.addWidget(self.button1)
        vbox.addWidget(self.city_name)
        vbox.addWidget(self.temperature)
        vbox.addWidget(self.time_label)
        
        hbox = QHBoxLayout()
        hbox.addWidget(self.weather_emoji)
        hbox.addWidget(self.arrow_label)
        hbox.addWidget(self.weather_info)
        vbox.addLayout(hbox) 
        
 
        self.setLayout(vbox)

        self.label1.setObjectName("label1")
        self.button1.setObjectName("button1")
        self.input.setObjectName("input")
        self.weather_info.setObjectName("weather_info")
        self.weather_emoji.setObjectName("weather_emoji")
        self.temperature.setObjectName("temperature")
        self.city_name.setObjectName("city_name")
        self.time_label.setObjectName("time_label")
        self.shadow1.setObjectName("shadow1")
        self.shadow2.setObjectName("shadow2")
    



        self.weather_info.setAlignment(Qt.AlignCenter)
        self.weather_emoji.setAlignment(Qt.AlignCenter)
        self.temperature.setAlignment(Qt.AlignCenter)
        self.label1.setAlignment(Qt.AlignCenter)
        self.city_name.setAlignment(Qt.AlignCenter)
        self.time_label.setAlignment(Qt.AlignCenter)
       

        self.input.setPlaceholderText("Enter location e.g. berlin")
        

        self.label1.setStyleSheet(
             "font-size: 42px;"
             "font-weight: bold;"
             "font-family: berlin sans FB demi;"
             "color: black;" 
             "font-style: italic;"
             )
        self.button1.setStyleSheet("""
                                   QPushButton{
                                  font-size: 37px;
                                  font-family: berlin sans FB;
                                  border: 5px solid;
                                  border-radius: 13px;
                                  background-color: hsl(44, 0%, 0%);
                                  color: white;}
                                   
                                   QPushButton:hover{
                                  background-color: hsl(0, 1%, 35%);
                                  color: white;
                                  border: 0px solid;                                  
                                   }""")
        
        self.input.setStyleSheet(
             "font-size: 35px;"
             "font-family:  berlin sans FB;"
             "border: 4px solid black;"
             "border-radius: 30px;" 
             "padding: 9px;"
             )
        self.setStyleSheet("""
                           QLabel#weather_info{
                                  font-size: 40px;
                                  font-family: berlin sans FB;
                           }
                           QLabel#weather_emoji{
                                  font-weight: bold;
                                  font-size: 55px;
                                  font-family: Segoe UI emoji;
                           }""")
        self.temperature.setStyleSheet(
                                    "font-size: 35px;" 
                                    "font-family: berlin sans FB;"
             )
        self.city_name.setStyleSheet(
                                    "font-size: 35px;"
                                    "font-family: berlin sans FB"
             )
        self.time_label.setStyleSheet(
                                    "font-size: 30px;" 
                                    "font-style: italic;"
             )
        self.arrow_label.setStyleSheet(
             "font-size: 50px;"
             "font-weight: bold;"
        )
        self.shadow0.setBlurRadius(25)
        self.shadow0.setOffset(0, 0)

        self.weather_emoji.setGraphicsEffect(self.shadow0)

        self.shadow1.setBlurRadius(20)
        self.shadow1.setOffset(10, 10)

        self.button1.setGraphicsEffect(self.shadow1)

        self.shadow2.setBlurRadius(10)
        self.shadow2.setOffset(5, 5)

        self.input.setGraphicsEffect(self.shadow2)
                           
        
        self.button1.clicked.connect(self.get_weather)
        
    def get_weather(self):
        
        api_key = "225cdcbb7fd48f2175ef7b984a26313b"
        city = self.input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)


        except requests.exceptions.HTTPError as http_error:
            if response.status_code ==  400:
                    self.display_error("Bad Request:\nPlease check your input.\n❌")
            
            elif response.status_code == 401:
                    self.display_error("Unauthorized:\nInvalid API key.")
            
            elif response.status_code == 403:
                    self.display_error("Forbidden:\nAccess denied.")
            
            elif response.status_code == 404:
                    self.display_error("Not found:\nCity not found")
            
            elif response.status_code == 500:
                    self.display_error("Internal server error:\nPlease try again later.")
            
            elif response.status_code == 502:
                    self.display_error("Bad gateway:\nInvalid response from server")
            
            elif response.status_code == 503:
                    self.display_error("Service unavailable:\nServer is down.")
            
            elif response.status_code == 504:
                    self.display_error("Gateway timeout:\nNo response from the server")
            
            else:
                    self.display_error(f"HTTP error occurred:\n{http_error}")
        
        except requests.exceptions.ConnectionError:
            self.display_error("Connection error:\nCheck your internet connection.")
        
        except requests.exceptions.Timeout:
            self.display_error("Timeout error:\nThe request timed out")
        
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects:\nCheck the URL")
       
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request error:\n{req_error}")

    def display_error(self, message):
        self.temperature.setStyleSheet(
             "font-size: 27px;" 
             "font-family: berlin sans FB;"
             )
        self.temperature.setText(message)
        self.weather_emoji.clear()
        self.weather_info.clear()
        self.city_name.clear()
        self.time_label.clear()
        self.arrow_label.clear()

    def display_weather(self, data):
        self.temperature.setStyleSheet(
            "font-size: 30px;"
        )
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]
        utc_timestamp = data["dt"]
        timezone_offset = data["timezone"]
        local_time = datetime.datetime.utcfromtimestamp(
            utc_timestamp + timezone_offset
        )
        icon = data["weather"][0]["icon"]
        formatted_time = local_time.strftime("%I:%M %p")

        
        self.city_name.setText(f"Location: {self.input.text()}")
        self.temperature.setText(f"Temperature: {temperature_c:.1f}°C")
        self.weather_emoji.setText(self.get_weather_emoji
                                   (weather_id, icon)
                                   )
        self.weather_info.setText(weather_description.capitalize())
        self.time_label.setText(f" Local time: {formatted_time}")
        self.arrow_label.setText("---->")

   

    @staticmethod
    def get_weather_emoji(weather_id, icon):
        if 200 <= weather_id <= 232:
            return  "🌩️"
        
        elif 300 <= weather_id <= 321:
            return "🌦️"
        
        elif 500 <= weather_id <= 531:
            return "🌧️"
        
        elif 600 <= weather_id <= 622:
            return "❄️"
        
        elif 701 <= weather_id <= 741:
            return "🌫️"
        
        elif weather_id == 762:
            return "🌋"
        
        elif weather_id == 771:
            return "💨"
        
        elif weather_id == 781:
            return "🌪️"
        
        elif weather_id == 800:
            return "☀️" if icon.endswith("d") else "🌛"
        
        elif 801 <= weather_id <= 804:
            return "☁️"
        
        else:
            return ""



if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())