from PyQt6.QtWidgets import QWidget, QHBoxLayout, QPushButton, QButtonGroup
from PyQt6.QtCore import pyqtSignal


class NavBar(QWidget):
    pageRequested = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        root = QHBoxLayout(self)
        root.setContentsMargins(14, 6, 14, 10)
        root.setSpacing(10)

        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        self.btn_grid = QPushButton("Grid page")
        self.btn_form = QPushButton("Form page")
        self.btn_mix = QPushButton("Mixed page")

        for i, b in enumerate([self.btn_grid, self.btn_form, self.btn_mix]):
            b.setCheckable(True)
            self.group.addButton(b, i)
            root.addWidget(b)

        root.addStretch(1)

        self.group.idClicked.connect(self.pageRequested.emit)
        self.btn_grid.setChecked(True)
