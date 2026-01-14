import sys
from PyQt5.QtWidgets import QWidget, QApplication, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QGraphicsDropShadowEffect
from PyQt5.QtCore import Qt, QTime, QTimer

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0, 0, 0)
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.shadow1 = QGraphicsDropShadowEffect(self)
        self.shadow2 = QGraphicsDropShadowEffect(self)
        self.shadow3 = QGraphicsDropShadowEffect(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)

        vbox.addLayout(hbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.setStyleSheet("""
        QPushButton{
        font-size: 50px;
        font-family: berlin sans FB;
        padding: 10px;
        border: 2px solid black;
        border-radius: 10px;
        background-color: lightgray;
        }
        QPushButton:hover{
        background-color: lightblue;
        }
        """)

        self.time_label.setStyleSheet(
            "font-size: 120px;"
            "font-family: calibri;"
            "font-weight: bold;"
            "border: 2px solid black;"
            "border-radius: 10px;"
            "padding: 10px;"
            "background-color: lightblue;"
        )

        self.shadow1.setBlurRadius(10)
        self.shadow1.setOffset(2, 4)
        self.start_button.setGraphicsEffect(self.shadow1)

        self.shadow2.setBlurRadius(10)
        self.shadow2.setOffset(2, 4)
        self.stop_button.setGraphicsEffect(self.shadow2)

        self.shadow3.setBlurRadius(10)
        self.shadow3.setOffset(2, 4)
        self.reset_button.setGraphicsEffect(self.shadow3)

        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText(self.format_time(self.time))

    def format_time(self, time):
        hours = time.hour()
        minutes = time.minute()
        seconds = time.second()
        milliseconds = time.msec() // 10
        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())
