from PyQt6.QtWidgets import QLabel, QHBoxLayout, QVBoxLayout
from PyQt6.QtCore import Qt

from ..base_card import BaseCard
from ..json.request_api import get_forecast_data
from ..json.load_image import load_image

class Forecast3hCard(BaseCard):
    def __init__(self, city):
        BaseCard.__init__(self, title= "Прогноз погоди до кінця дня")
        
        self.setFixedSize(788, 157)
        
        self.hours_layout = QHBoxLayout()
        self.layout.addLayout(self.hours_layout)
        
        forecast_list = get_forecast_data(city)
        
        for item in forecast_list:
            column = QVBoxLayout()
            
            time_label = QLabel(item["dt_txt"][11:13]) 
            time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            time_label.setObjectName("forecastTime")
            column.addWidget(time_label)
            
            icon_label = QLabel()
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon_label.setPixmap(load_image(f"{item["weather"][0]["icon"]}.png", 24, 24))
            column.addWidget(icon_label)
            
            temp_label = QLabel(f"{round(item["main"]["temp"])}°")
            temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            temp_label.setObjectName("forecastTemp")
            column.addWidget(temp_label)
            
            self.hours_layout.addLayout(column)