from os.path import abspath, join

from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QPixmap, QImage

def search_path(filename: str): 
    return abspath(join(__file__, "..", "..", "..", "icons", filename))

def load_image(filename, width, height):
    path = search_path(filename)
    image = Image.open(path)
    qt_image = ImageQt(image)
    return QPixmap(QImage(qt_image)).scaled(width, height)