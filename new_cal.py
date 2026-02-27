import sys
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPainter, QPen
from PySide6.QtGui import QKeyEvent

class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
            
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.showFullScreen()

        self.x = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.step)
        self.timer.start(30)  # speed (ms)

    def step(self):
        self.x += 10
        if self.x > self.width():
            self.timer.stop()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        pen = QPen(Qt.red, 5)
        painter.setPen(pen)
        painter.drawLine(0, 200, self.x, 200)
        
    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key_Escape:
            self.close()
        
        
    


app = QApplication(sys.argv)
w = Overlay()
sys.exit(app.exec())
