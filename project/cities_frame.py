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
            card.signal_card_clicked.connect(self.click_on_card) #прив'язуємо сигнал натискання на картку до функції
            self.left_main_layout.addWidget(card)
            self.cards.append(card)
        
    #функція для виділення картки яку вибрали 
    def click_on_card(self, active_card):
        for card in self.cards:
            if card == active_card:
                card.setStyleSheet("background-color: rgba(0, 0, 0, 0.25);")
                card.name_label.setText(f"⁠▸⁠ {card.city_name}")
            else:
                card.setStyleSheet("background-color: transparent;")

        self.left_main_layout.addStretch() #притискаємо картки догори

   
                
