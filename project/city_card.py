import os 

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QFrame, QGridLayout
from PyQt6.QtGui import QFont

from .json.request_api import get_weather_data

class CityCard(QFrame):
    def __init__(self, city):
        super().__init__()
        
        self.setObjectName("Card")
        self.setFixedHeight(86)
        #смуга внизу картки
        self.setStyleSheet(" #Card {border-bottom: 1px solid rgba(255, 255, 255, 0.2); background: transparent; }")
        
        self.icon_label = QLabel()
        self.icon_label.setText("➤")
        self.icon_label.setStyleSheet("font-size: 13px; color: white; background: transparent;")
        
        weather = get_weather_data(city) 
        
        #створюємо та налаштовуємо позначку (назву) міста 
        self.name_label = QLabel(weather["city"])
        self.name_label.setStyleSheet("font-size: 21px; font-weight: 600; color: white;")

        # позначка часу на картці
        self.time_label = QLabel(weather["time"])
        self.time_label.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.8);")
        
        # позначка стану погоди (хмарно, сонячно...)
        self.condition_label = QLabel(weather["description"])
        self.condition_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.condition_label.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.8);")
        
        #позначка температури у місці
        self.temp_label = QLabel(f"{weather["temp"]}°")
        temp_font = QFont("Arial", 40) #налаштування шрифта для температури
        self.temp_label.setFont(temp_font)
        self.temp_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.temp_label.setStyleSheet("font-weight: 300; color: white;")
        
        #позначка діапазону від максимальнох до мінімальної погоди
        self.range_label = QLabel(f"Макс.: {weather["t_max"]}°, мін.: { weather["t_min"]}°")
        self.range_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.range_label.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.8);")
        
        #створюємо сітку для того щоб помістити у такому порядку характеристики картки (назва міста, температура...)
        layout = QGridLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        
        #додаємо картки на layout по індексам сітки
        layout.addWidget(self.name_label, 0, 0)
        layout.addWidget(self.time_label, 1, 0 )
        layout.addWidget(self.condition_label, 2, 0)
        layout.addWidget(self.temp_label, 0, 1, 2, 1)
        layout.addWidget(self.range_label, 2, 1)  