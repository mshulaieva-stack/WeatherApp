from os.path import abspath, join, exists

from PyQt6.QtCore import Qt

from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QPixmap, QImage

def search_path(filename: str): 
    return abspath(join(__file__, "..", "..", "..", "icons", filename))

def load_image(filename, width, height):
    path = search_path(filename)
    
    #перевірка, якщо картинки у папці немає то пусте місце
    if not exists(path):
        return QPixmap()
    
    image = Image.open(path)
    qt_image = ImageQt(image)
    return QPixmap(QImage(qt_image)).scaled(width, 
                                            height,
                                            Qt.AspectRatioMode.KeepAspectRatio,
                                            Qt.TransformationMode.SmoothTransformation) #для згладжування картинки
