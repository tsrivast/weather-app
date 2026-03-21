import sys  # sys - This module handles system variables for your python interpreter
import requests  # request - handles sending request to api
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
# QtWidgets are the building blocks of the python. From the package PyQt5, import the ABOVE modules
# To work with the alignment, import the BELOW modules
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon


# Below new class will be inheriting from the parent class QWidget
class WeatherApp(QWidget):
    def __init__(self):  # Defining a constructor
        super().__init__()  # Passing args to parent class in case we have args.
        # Within the constructor of WatherApp class, we will define different Widgets which will belong to the
        # Weather_app obj which we created below in main()
        self.city_Label = QLabel("Enter City name", self)  # We are adding this label to our Weather app object
        self.city_input = QLineEdit(self)  # Adding a text box for input
        self.get_weather_button = QPushButton("Get the weather", self)
        self.get_temperature = QLabel(self)
        self.emoji = QLabel(self)
        self.description = QLabel(self)
        self.initUI()  # Calliung the UI method
        self.setWindowIcon(QIcon("unnamed.jpg"))

    # Defining a method to intialize a user interface
    def initUI(self):
        self.setWindowTitle("Weather App")

        # Defining the obj for vertical alignment of the Widgets
        vbox = QVBoxLayout()

        vbox.addWidget(self.city_Label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.get_temperature)
        vbox.addWidget(self.emoji)
        vbox.addWidget(self.description)

        self.setLayout(vbox)

    #Doing center allignment for the Qwidgets
        self.city_Label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.get_temperature.setAlignment(Qt.AlignCenter)
        self.emoji.setAlignment(Qt.AlignCenter)
        self.description.setAlignment(Qt.AlignCenter)

    # We need to set the styles.But styles are set only on object names
    # So we need to create style objects
        self.city_Label.setObjectName("city_Label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.get_temperature.setObjectName("get_temperature")
        self.emoji.setObjectName("emoji")
        self.description.setObjectName("description")

    # Setting the styling sheets
        self.setStyleSheet("""
            QLabel, QPushButton{
                  font-family: Ariel;
            }
            QLabel#city_Label{
                font-size: 50px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#get_temperature{
                font-size: 60px;
            }
            QLabel#emoji{
                font-size: 70px;
                font-family: segoe UI emoji;
            }
            QLabel#description{
                font-size: 80px;
            }
        """)

        #We need to connect the input to a slot. This mean something should verfify on clicking get weather
        self.get_weather_button.clicked.connect(self.get_weather)

    # Defining a get weather method
    def get_weather(self):
        print("You get the weather")

        api_key = "899898f8096aae453a29eee476795c92"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
                # When we make an API request, we get a response obj.
                response = requests.get(url)
                response.raise_for_status()     # The try block does not raise the exception by itself.
                # So we need to add above method to raise the exception.

                # Now we need to convert it to json format
                data = response.json()

                if data["cod"] == 200:
                    self.display_weather(data)
        except requests.exceptions.HTTPError as http_error:   # This exception is found in the request module, So you to access the module.
            match response.status_code:
                case 400:
                    self.display_error("Bad Request\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized \nInvalid API key")
                case 403:
                    self.display_error("Forbidden\nAccess is Denied")
                case 404:
                    self.display_error("Not Found\nCity not found")
                case 500:
                    self.display_error("Internal Server Error\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway\nInvalid response from the server")
                case 503:
                    self.display_error("Service not Available\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout\nNo response from the server")
                case _:
                    self.display_error(f"HTTP error occured \n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error: \nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects \nCheck the URL")
        except requests.exceptions.RequestException as req_error:  # Network exceptions mostly
            self.display_error(f"Request Error: \n{req_error}")

    # Defining an error method
    def display_error(self, message):
        self.get_temperature.setText(message)

    # If no error, display the weather from the data
    def display_weather(self, data):
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_description = data["weather"][0]["description"]
        self.get_temperature.setText(f"{temperature_c:.02f}°C")
        weather_id = data["weather"][0]["id"]
        print(weather_id)
        self.emoji.setText(self.display_weather_emoji(weather_id))
        print(temperature_description)
        self.description.setText(f"{temperature_description}")

    @staticmethod
    def display_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈"
        elif 300 <= weather_id <= 321:
            return "🌦🌦"
        elif 500 <= weather_id <= 531:
            return "🌧🌧🌧"
        elif 600 <= weather_id <= 622:
            return "❄❄❄❄❄"
        elif 701 <= weather_id <= 741:
            return "🌫🌫🌫🌫🌫"
        elif weather_id == 762:
            return "🌋🌋🌋🌋🌋🌋🌋🌋"
        elif weather_id == 771:
            return "💨💨💨💨💨"
        elif weather_id == 781:
            return "🌪🌪🌪🌪🌪🌪"
        elif weather_id == 800:
            return "🌞🌞🌞🌞🌞🌞"
        elif 801 <= weather_id <= 804:
            return "☁☁☁☁"
        else:
            return ""


# Calling the app directly from the main. If we do that, then we create the weather object
if __name__ == "__main__":  # If this statement is true, we create the following app obj
    app = QApplication(sys.argv)  # To send command line arg
    Weather_app = WeatherApp()  # Create a obj to call WeatherApp
    Weather_app.show()  # Display the window
    sys.exit(app.exec_())  # Window stays open
