# PyQt5 Buttons
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton ,QLabel
from PyQt5.QtGui import QIcon, QPixmap

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1600,800,500,500)
        self.setWindowTitle("PyQt5 Buttons")
        self.setWindowIcon(QIcon("spongebob.jpg"))
        self.button = QPushButton("Click me!", self)
        self.label = QLabel("Hello", self)
        self.initUI()

    def initUI(self):
        self.button.setGeometry(150, 200, 200, 100)
        self.button.setStyleSheet("font-size: 30px;"
                                  "font: arial;")

        # with buttons, you need a signal that is connected to a slot
        # the signal is an event, the slot is an action the
        # self.on_click will take when the signal occurs
        self.button.clicked.connect(self.on_click)

        self.label.setGeometry(150,300,200,100)
        self.label.setStyleSheet("font-size: 50px;"
                                 "font: arial;")

    def on_click(self):
        print("Button Clicked!")
        self.button.setText("Clicked!")

        # when the button is clicked, it will no longer be clickable
        self.button.setDisabled(True)

        # label will be changed when button is clicked
        self.label.setText("Goodbye!")



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

# If we are running this file directly, call the main function to begin
if __name__ == "__main__":
    main()