import os 

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QLabel, QFrame, QGridLayout
from PyQt6.QtGui import QFont

from .json.request_api import get_weather_data

CARD_WIDTH = 330
CARD_HEIGHT = 98

class CityCard(QFrame):

    #створюємо сигнал - функцію PyQt, який буде працювати при натисканні на картку
    signal_card_clicked = pyqtSignal(object)

    def __init__(self, city):
        QFrame.__init__(self)
        
        self.setObjectName("Card")
        self.setFixedSize(CARD_WIDTH, CARD_HEIGHT)

        weather = get_weather_data(city) 
        
        self.city_name = weather["city"]
        #створюємо та налаштовуємо позначку (назву) міста 
        self.name_label = QLabel(self.city_name)
        self.name_label.setObjectName("cityName")

        # позначка часу на картці
        self.time_label = QLabel(weather["time"])
        self.time_label.setObjectName("cityTime")
        
        # позначка стану погоди (хмарно, сонячно...)
        self.condition_label = QLabel(weather["description"])
        self.condition_label.setObjectName("cityCondition")
        self.condition_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
        #позначка температури у місці
        self.temp_label = QLabel(f"{weather["temp"]}°")
        temp_font = QFont("Arial", 40) #налаштування шрифта для температури
        self.temp_label.setFont(temp_font)
        self.temp_label.setObjectName("cityTemp")
        self.temp_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        #позначка діапазону від максимальнох до мінімальної погоди
        self.range_label = QLabel(f"Макс.: {weather['t_max']}°, мін.: {weather['t_min']}°")
        self.range_label.setObjectName("cityRangeTemp")
        self.range_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        #створюємо сітку для того щоб помістити у такому порядку характеристики картки (назва міста, температура...)
        layout = QGridLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        
        #додаємо картки на layout по індексам сітки
        layout.addWidget(self.name_label, 0, 0)
        layout.addWidget(self.time_label, 1, 0 )
        layout.addWidget(self.condition_label, 2, 0)
        layout.addWidget(self.temp_label, 0, 1, 2, 1)
        layout.addWidget(self.range_label, 2, 1)  
        
        
    #вбудована функція PyQt6, яка відловлює клік мишкою на картку і запускає наш сигнал
    #параметр event відповідає за подію натискання мишкою на картку 
    def mousePressEvent(self, event):
        self.signal_card_clicked.emit(self)
        
