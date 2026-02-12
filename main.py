import sys

from PyQt6 import uic
from PyQt6.QtGui import QPixmap, Qimage
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API_KEY_STATIC = 'f6925f21-18ad-4cc9-8e2f-8d4ad6788d7c'


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUI('main_window.ui', self)

        self.map_zoom = 10
        self.map_ll = [37.977751, 55.757718]
        self.map_key = ''

        self.refresh_map()

        def keyPressEvent(self):
            pass

        def refresh_map(self):
            map_params = {
                "ll": ','.join(map(str,self.map_ll)),
                "z": self.map_zoom,
                "apikey": API_KEY_STATIC,
            }
            session = requests.Session()
            retry = Retry(total=10, connect=5, backoff_factror=0.5)
            adapter = HTTPAdapter(max_retries=retry)
            session.mount('http://',adapter)
            session.mount('http://', adapter)
            response = session.get('https://static-maps.yandex.ru/v1',
                                   params=map_params)
            img = QImage.fromData(response.connect)
            pixmap = QPixmap.fromImage(img)
            self.g_map.setPixmap(pixmap)