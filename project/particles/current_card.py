from PyQt6.QtWidgets import QLabel, QHBoxLayout
from PyQt6.QtCore import Qt

from ..base_card import BaseCard
from ..json.request_api import get_weather_data
from ..json.load_image import load_image

class CurrentCard(BaseCard):
    def __init__(self, city):
        BaseCard.__init__(self, title= "➤  Поточна позиція")
        self.setFixedSize(390, 303)
        
        weather = get_weather_data(city)
        
        self.city_label = QLabel(weather["city"])
        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.city_label.setObjectName("cityLabel")
        self.layout.addWidget(self.city_label)
        
        self.temp_icon_layout = QHBoxLayout()
        self.temp_icon_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_icon_layout.setSpacing(8)
        
        self.icon_label = QLabel()
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_label.setPixmap(load_image(f"{weather["icon"]}.png", 76, 76))
        self.temp_icon_layout.addWidget(self.icon_label)
        
        self.temp_label = QLabel(f"{weather["temp"]}°")
        self.temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_label.setObjectName("tempLabel")
        self.temp_icon_layout.addWidget(self.temp_label)
        
        self.layout.addLayout(self.temp_icon_layout)
        
        self.condition_label = QLabel(weather["description"])
        self.condition_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.condition_label.setObjectName("conditionLabel")
        self.layout.addWidget(self.condition_label)

        self.range_label = QLabel(f"Макс.: {weather['t_max']}°, мін.: {weather['t_min']}°")
        self.range_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.range_label.setObjectName("rangeLabel")
        self.layout.addWidget(self.range_label)
        
    def update_city(self, city):
        weather = get_weather_data(city)
        
        self.city_label.setText(weather["city"])
        self.icon_label.setPixmap(load_image(f"{weather['icon']}.png", 76, 76))
        self.temp_label.setText(f"{weather['temp']}°")
        self.condition_label.setText(weather["description"])
        self.range_label.setText(f"Макс.: {weather['t_max']}°, мін.: {weather['t_min']}°")  
    