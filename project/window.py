from os.path import abspath, join

from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)
from .cities_frame import CitiesFrame
from .particles.current_card import CurrentCard
from .particles.datetime_card import DateTimeCard
from.particles.forecast_card import Forecast3hCard
from.particles.graph_card import Graph

WINDOW_W = 1198
WINDOW_H = 800
LEFT_W = 370
MARGIN = 20

class MainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        
        self.setWindowTitle("Weather app")
        self.setFixedSize(WINDOW_W, WINDOW_H)
        
        #центральний віджет нашого вікна
        central = QWidget()
        central.setObjectName("centralWidget")
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        #створення лівої частини вікна
        self.cities_frame = CitiesFrame()
        self.cities_frame.setFixedWidth(LEFT_W)
        root.addWidget(self.cities_frame)


        self.right_frame = QFrame()
        root.addWidget(self.right_frame)

        main_right_layout = QVBoxLayout(self.right_frame)
        main_right_layout.setContentsMargins(MARGIN, MARGIN, MARGIN, MARGIN)
        main_right_layout.setSpacing(MARGIN)

        #створення трьох блоків у правій частині вікна
        self.top_bar = self.make_frame(36)
        main_right_layout.insertWidget(0, self.top_bar)
        
        cards_layout = QHBoxLayout()
        cards_layout.setContentsMargins(0, 0, 0, 0)
        cards_layout.setSpacing(16)
        
        if len(self.cities_frame.cards) > 0:
            first_city = self.cities_frame.cards[0].city_name
        
        self.current_card = CurrentCard(first_city)
        cards_layout.addWidget(self.current_card, stretch= 1)
        
        #привʼязуємо до сигналу виділеної картки оновлення міста 
        self.cities_frame.city_selected.connect(self.current_card.update_city)
        
        self.datetime_card = DateTimeCard(first_city)
        cards_layout.addWidget(self.datetime_card, stretch= 1)
        
        self.forecast_card = Forecast3hCard(first_city)
        main_right_layout.insertWidget(2, self.forecast_card)
        
        self.graph_card = Graph()
        main_right_layout.insertWidget(3, self.graph_card)

        main_right_layout.insertLayout(1, cards_layout)
        main_right_layout.addStretch()

    #функція, яка створює три однакові блоки з однаковим кольором
    def make_frame(self, height):
        block = QFrame()
        block.setFixedHeight(height)
        block.setStyleSheet("background-color: #22252A")
        return block
    

def load_style():
    path = abspath(join(__file__, "..", "..", "styles.qss"))
    with open(path, encoding= "utf-8") as file:
        return file.read()