from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QLineEdit, QTextEdit, QMessageBox)
from graph import BipartiteGraph
from graphalgo import KuhnAlgorithm

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Алгоритм Куна - Максимальное паросочетание")
        self.resize(600, 400)
        self.graph = None

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)

        settings_layout = QHBoxLayout()
        self.left_input = QLineEdit()
        self.left_input.setPlaceholderText("Вершин в левой доле")
        self.right_input = QLineEdit()
        self.right_input.setPlaceholderText("Вершин в правой доле")
        
        settings_layout.addWidget(QLabel("Левая доля:"))
        settings_layout.addWidget(self.left_input)
        settings_layout.addWidget(QLabel("Правая доля:"))
        settings_layout.addWidget(self.right_input)
        
        layout.addLayout(settings_layout)

        layout.addWidget(QLabel("Введите ребра (формат: u v, где u - левая, v - правая, с новой строки):"))
        self.edges_input = QTextEdit()
        layout.addWidget(self.edges_input)

        buttons_layout = QHBoxLayout()
        self.calc_button = QPushButton("Найти максимальное паросочетание")
        self.calc_button.clicked.connect(self.calculate_matching)
        buttons_layout.addWidget(self.calc_button)
        layout.addLayout(buttons_layout)

        layout.addWidget(QLabel("Результат:"))
        self.result_output = QTextEdit()
        self.result_output.setReadOnly(True)
        layout.addWidget(self.result_output)

    def calculate_matching(self):
        try:
            left_count = int(self.left_input.text())
            right_count = int(self.right_input.text())
            
            self.graph = BipartiteGraph(left_count, right_count)
            
            edges_text = self.edges_input.toPlainText().strip().split('\n')
            for line in edges_text:
                if not line.strip(): continue
                u, v = map(int, line.split())
                self.graph.add_edge(u, v)
                
            algo = KuhnAlgorithm(self.graph)
            matching = algo.find_maximum_matching()
            
            res_str = f"Найдено ребер в паросочетании: {len(matching)}\n\n"
            for u, v in matching:
                res_str += f"Левая {u} - Правая {v}\n"
            self.result_output.setText(res_str)
            
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Проверьте правильность ввода данных. Ожидаются целые числа.")
