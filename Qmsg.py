from PySide6.QtWidgets import QWidget, QApplication, QVBoxLayout,QHBoxLayout, QPushButton
from PySide6.QtCore import Qt, QRect, QPoint, QSize


app = QApplication()

class wow(QWidget):
    def __init__(self):
        super().__init__()
        mlay = QHBoxLayout()
        bexit = QPushButton('Exit')
        bminimize = QPushButton('Minimize')
        b1 = QPushButton('1')
        b2 = QPushButton('2')
        b3 = QPushButton('3')
        b4 = QPushButton('4')
        vlay1 = QVBoxLayout()
        vlay2 = QVBoxLayout()
        vlay1.closestAcceptableSize(b3, QSize(0,0))
        mlay.addLayout(vlay1)
        mlay.addLayout(vlay2)
        vlay1.addWidget(bminimize)
        vlay1.addWidget(b1, alignment=Qt.AlignmentFlag.AlignTop)
        vlay1.addWidget(b2, alignment=Qt.AlignmentFlag.AlignTop)
        vlay2.addWidget(bexit)
        vlay2.addWidget(b3, alignment=Qt.AlignmentFlag.AlignRight)
        vlay2.addWidget(b4) 
        

        
        
        self.setLayout(mlay)
        
        
        
        
        
        
        
win = wow()
win.show()
app.exec()
            