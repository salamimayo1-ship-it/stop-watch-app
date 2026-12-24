import sys
from PyQt5.QtWidgets import (QApplication, QWidget,QHBoxLayout, QVBoxLayout,
                              QPushButton, QLabel)
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QIcon

class mainwidget(QWidget):
    def __init__(self):
        super().__init__()

        self.label = QLabel("00:00:00.000", self)
        self.pushbutton1 = QPushButton("start", self)
        #self.label.setGeometry(0, 0, 500, 200)
        self.pushbutton2 = QPushButton("stop", self)
        self.pushbutton3 = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.time_label = QTime(0, 0, 0, 0)

        self.initui()

    def initui(self):
        self.setWindowTitle("ATOM - STOP WATCH")
        self.setWindowIcon(QIcon("image.png"))

        self.setStyleSheet(""" QPushButton, QLabel{ font-size: 50px;              
                                                    font-family: TimeNewRoman;                                      
                                                    padding: 10px 25px;
                                                    font-weight: bold;
                                                    }
                                QPushButton:hover{
                                                    background-color: lightcyan;
                                                    }
                                QLabel{
                                        background-color: cyan;
                                        }""")

        vbox = QVBoxLayout()
        vbox.addWidget(self.label)

        hbox = QHBoxLayout()
        hbox.addWidget(self.pushbutton1)
        hbox.addWidget(self.pushbutton2)
        hbox.addWidget(self.pushbutton3)


        self.label.setAlignment(Qt.AlignCenter)

        vbox.addLayout(hbox)
        self.setLayout(vbox)
        self.timer.timeout.connect(self.update_time)


        self.pushbutton1.clicked.connect(self.start)
        self.pushbutton2.clicked.connect(self.stop)
        self.pushbutton3.clicked.connect(self.reset)


    def update_time(self):
        self.time_label = self.time_label.addMSecs(10)
        self.label.setText(self.format(self.time_label))

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time_label = QTime(0, 0, 0, 0)
        self.label.setText(self.format(self.time_label))

    def format(self, time):
        hrs = time.hour()
        mins = time.minute()
        secs = time.second()
        msec = time.msec()
        return f"{hrs:02}:{mins:02}:{secs:02}.{msec:03}"


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = mainwidget()
    widget.show()
    sys.exit(app.exec_())