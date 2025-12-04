# main.py
import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QTabWidget,
                               QWidget, QVBoxLayout, QLabel, QTextEdit,
                               QPushButton, QLineEdit, QHBoxLayout)
from PySide6.QtCore import Qt
import tasks


class Task1Tab(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()
        self.label = QLabel("Задание 1: 1_000_000 строк из случайных символов")
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        btn = QPushButton("Выполнить задание 1")
        btn.clicked.connect(self.run_task1)

        layout.addWidget(self.label)
        layout.addWidget(btn)
        layout.addWidget(self.result_text)
        self.setLayout(layout)

    def run_task1(self):
        result = tasks.show_first_five()
        self.result_text.setText('\n'.join(result))


class Task2Tab(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()
        self.label = QLabel("Задание 2: Арифметическая последовательность")
        self.a0_input = QLineEdit()
        self.a0_input.setPlaceholderText("Начальное значение a0 (по умолчанию -0.5)")
        self.d_input = QLineEdit()
        self.d_input.setPlaceholderText("Шаг d (по умолчанию 0.1)")
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        btn = QPushButton("Выполнить задание 2")
        btn.clicked.connect(self.run_task2)

        layout.addWidget(self.label)
        layout.addWidget(self.a0_input)
        layout.addWidget(self.d_input)
        layout.addWidget(btn)
        layout.addWidget(self.result_text)
        self.setLayout(layout)

    def run_task2(self):
        try:
            a0 = float(self.a0_input.text()) if self.a0_input.text() else -0.5
            d = float(self.d_input.text()) if self.d_input.text() else 0.1
        except ValueError:
            self.result_text.setText("Ошибка: введите числа")
            return
        result = tasks.show_first_fifty(a0, d)
        self.result_text.setText('\n'.join(map(str, result[:50])))


class Task3Tab(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()
        self.label = QLabel("Задание 3: Фильтр городов (длина >5, иначе '-')")
        self.input_cities = QLineEdit()
        self.input_cities.setPlaceholderText("Введите города через пробел")
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        btn = QPushButton("Выполнить задание 3")
        btn.clicked.connect(self.run_task3)

        layout.addWidget(self.label)
        layout.addWidget(self.input_cities)
        layout.addWidget(btn)
        layout.addWidget(self.result_text)
        self.setLayout(layout)

    def run_task3(self):
        cities_str = self.input_cities.text()
        if not cities_str:
            cities_str = "Москва Сочи Берлин Париж Лондон"
        result = tasks.filter_cities(cities_str)
        self.result_text.setText('\n'.join(result))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лабораторная работа 4 - Вариант 4")
        self.setGeometry(100, 100, 800, 600)

        self.tabs = QTabWidget()
        self.tabs.addTab(Task1Tab(), "Задание 1")
        self.tabs.addTab(Task2Tab(), "Задание 2")
        self.tabs.addTab(Task3Tab(), "Задание 3")

        self.setCentralWidget(self.tabs)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())