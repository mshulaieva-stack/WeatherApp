from PyQt6.QtWidgets import QFrame , QVBoxLayout, QHBoxLayout

from .city_card import CityCard
from .theme_button import create_theme_toggle

#список міст
CITIES = ["Dnipro", "Kyiv", "Bratislava", "Warsaw", "Rome"]

#клас для створення усієї лівої панелі
class CitiesFrame(QFrame):
    def __init__ (self):
        super().__init__()
        
        self.setObjectName("citiesFrame")
        self.setStyleSheet("background-color: #425060;")
        
        self.left_main_layout = QVBoxLayout(self)
        self.left_main_layout.setContentsMargins(16, 16, 16, 16)
        self.left_main_layout.setSpacing(12)
        
        #верхня панель для кнопки перемикача
        top_switch = QHBoxLayout()
        top_switch.addStretch()
        
        #отримуємо капсулу та додаємо її на верхню панель
        toggle = create_theme_toggle()
        top_switch.addWidget(toggle)
        
        #додаємо на головний layout верхню панель
        self.left_main_layout.addLayout(top_switch)
        
        #список у якому зберігаються всі картки
        self.cards = []
        
        #перебираємо список з містами та створюємо картки на лівій панелі
        for city_data in CITIES:
            card = CityCard(city = city_data)
            self.left_main_layout.addWidget(card)
            self.cards.append(card)
        
        #перша картка у списку буде виділена
        if self.cards:
            self.select_card(self.cards[0])
            
        self.left_main_layout.addStretch() #притискаємо картки догори

    #функція для виділення картки яку ми вибрали
    def select_card(self, active_city: CityCard):
        for card in self.cards:
            if card == active_city:
                card.setStyleSheet("background-color: rgba(255, 255, 255, 0.1);")
            else:
                card.setStyleSheet("background-color: transparent;")

