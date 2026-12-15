from PyQt6.QtWidgets import QFrame , QVBoxLayout, QLabel

class BaseCard(QFrame):
    def __init__(self, title: str):
        QFrame.__init__(self)
        
        self.setFixedSize(390, 303)
        self.setObjectName("baseCard")
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(16, 16, 16, 16)
        self.layout.setSpacing(16)
        
        self.title_label = QLabel(title)
        self.title_label.setObjectName("titleCard")
        
        self.divider = QFrame()
        self.divider.setFixedHeight(1)
        self.divider.setStyleSheet("background-color: rgba(255, 255, 255, 0.2);")
        
        self.layout.insertWidget(0, self.title_label)
        self.layout.insertWidget(1, self.divider)
