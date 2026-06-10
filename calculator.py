
import sys

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QPushButton,
    QLineEdit
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class Calculator(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("GUI Calculator")
        self.setGeometry(300, 200, 350, 450)

        self.create_ui()

    def create_ui(self):

        # Main Layout
        main_layout = QVBoxLayout()

        # Display Screen
        self.display = QLineEdit()
        self.display.setFont(QFont("Arial", 24))
        self.display.setAlignment(Qt.AlignRight)
        self.display.setReadOnly(True)
        self.display.setFixedHeight(60)

        main_layout.addWidget(self.display)

        # Grid Layout
        grid_layout = QGridLayout()

        # Buttons
        buttons = [
            ('C', 0, 0),
            ('⌫', 0, 1),
            ('/', 0, 2),
            ('*', 0, 3),

            ('7', 1, 0),
            ('8', 1, 1),
            ('9', 1, 2),
            ('-', 1, 3),

            ('4', 2, 0),
            ('5', 2, 1),
            ('6', 2, 2),
            ('+', 2, 3),

            ('1', 3, 0),
            ('2', 3, 1),
            ('3', 3, 2),
            ('=', 3, 3),

            ('0', 4, 1),
            ('.', 4, 2)
        ]

        # Create Buttons
        for text, row, col in buttons:

            button = QPushButton(text)

            button.setFont(QFont("Arial", 18))
            button.setFixedSize(75, 60)

            # Button Style
            button.setStyleSheet("""
                QPushButton {
                    background-color: #2E2E2E;
                    color: white;
                    border-radius: 10px;
                }

                QPushButton:hover {
                    background-color: #444444;
                }
            """)

            button.clicked.connect(self.button_clicked)

            grid_layout.addWidget(button, row, col)

        main_layout.addLayout(grid_layout)

        # Window Style
        self.setStyleSheet("""
            QWidget {
                background-color: #1E1E1E;
            }

            QLineEdit {
                background-color: white;
                border-radius: 10px;
                padding: 10px;
            }
        """)

        self.setLayout(main_layout)

    def button_clicked(self):

        button = self.sender()
        text = button.text()

        current = self.display.text()

        try:

            # Clear Screen
            if text == 'C':
                self.display.clear()

            # Backspace
            elif text == '⌫':
                self.display.setText(current[:-1])

            # Equal
            elif text == '=':

                if current == "":
                    self.display.setText("Error")
                    return

                result = eval(current)

                self.display.setText(str(result))

            # Decimal Validation
            elif text == '.':

                last_num = current.split('+')[-1] \
                                  .split('-')[-1] \
                                  .split('*')[-1] \
                                  .split('/')[-1]

                if '.' not in last_num:
                    self.display.setText(current + text)

            # Operator Validation
            elif text in '+-*/':

                if current == "":
                    return

                if current[-1] in '+-*/':
                    return

                self.display.setText(current + text)

            # Number Input
            else:
                self.display.setText(current + text)

        except ZeroDivisionError:
            self.display.setText("Cannot divide by zero")

        except:
            self.display.setText("Invalid Input")


# Run Application
if __name__ == '__main__':

    app = QApplication(sys.argv)

    window = Calculator()
    window.show()

    sys.exit(app.exec_())

