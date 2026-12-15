from PyQt6.QtWidgets import QFrame, QHBoxLayout, QPushButton

#функція для перемикача теми
def create_theme_toggle():
    
    #біла капсула перемикача
    toggle = QFrame()
    toggle.setFixedSize(52, 24)
    toggle.setObjectName("toggle")
    
    #горизонтальний layout всередині капсули
    layout = QHBoxLayout(toggle)
    layout.setContentsMargins(3, 3, 3, 3)
    layout.addStretch()
    
    #темний кружечок з символом місяця
    moon_button = QPushButton("🌙")
    moon_button.setFixedSize(18, 18)
    moon_button.setObjectName("moonButton")
    
    #додаємо на капсулу темну кнопку з місяцем
    layout.addWidget(moon_button)
    
    return toggle