from PyQt6.QtWidgets import QLabel, QHBoxLayout

from ..base_card import BaseCard

class Forecast3hCard(BaseCard):
    def __init__(self):
        BaseCard.__init__(self, title= "Прогноз погоди до кінця дня")
        
        self.setFixedSize(788, 157)