from PyQt6.QtWidgets import QLabel, QHBoxLayout
from datetime import datetime, timezone, timedelta

from ..base_card import BaseCard
from ..json.request_api import get_weather_data

DAYS = [
    "Понеділок",
    "Вівторок",
    "Середа",
    "Четвер",
    "Пʼятниця",
    "Субота",
    "Неділя"
]

class DateTimeCard(BaseCard):
    def __init__(self, city):
        BaseCard.__init__(self, title="Сьогодні")
        self.setFixedSize(390, 303)
        
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 16, 0, 16)
        header_layout.setSpacing(16)
        
        self.day = QLabel()
        self.day.setObjectName("Day")
        header_layout.addWidget(self.day)
        header_layout.addStretch()
        
        self.date = QLabel()
        self.date.setObjectName("Date")
        header_layout.addWidget(self.date)
        
        self.layout.addLayout(header_layout)
        self.layout.addStretch()
        
        self.update_data_time(city)
        
    def update_data_time(self, city):
        weather = get_weather_data(city)
        timezone_offset = weather.get("timezone", 0)
        
        city_tz = timezone(timedelta(seconds= timezone_offset))
        now = datetime.now(city_tz)
        
        day_name = DAYS[now.weekday()]
        date = now.strftime("%d.%m.%Y")
        
        self.day.setText(day_name)
        self.date.setText(date)
            