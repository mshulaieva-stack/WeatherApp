from PyQt6.QtWidgets import QLabel, QHBoxLayout

from ..base_card import BaseCard

class Graph(BaseCard):
    def __init__(self):
        BaseCard.__init__(self, title= "Прогноз на 12 годин")
        
        self.setFixedSize(788, 197)