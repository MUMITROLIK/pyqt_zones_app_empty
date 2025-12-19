from typing import Callable, Optional
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QListWidget, QListWidgetItem,
    QSplitter, QTextEdit, QTableWidget, QTableWidgetItem, QGroupBox,
    QLineEdit, QPushButton, QSizePolicy
)
from PyQt6.QtCore import Qt
from app.widgets.card import InfoCard


class MixedPage(QWidget):
    def __init__(self, on_status: Optional[Callable[[str], None]] = None):
        super().__init__()
        self.on_status = on_status

        root = QHBoxLayout(self)
        root.setContentsMargins(14, 10, 14, 14)
        root.setSpacing(12)

        left_box = QGroupBox("Modules")
        left_box.setMinimumWidth(220)
        left_l = QVBoxLayout(left_box)
        left_l.setContentsMargins(12, 12, 12, 12)
        left_l.setSpacing(10)

        self.list = QListWidget()
        for name in ["Overview", "Logs", "Notes", "Table", "Export"]:
            QListWidgetItem(name, self.list)
        self.list.setCurrentRow(0)
        left_l.addWidget(self.list)

        right = QVBoxLayout()
        right.setSpacing(12)

        header_row = QHBoxLayout()
        header_row.setSpacing(12)

        header = QLabel("Mixed page - nested layouts + splitter + mini-form")
        header.setStyleSheet("font-size: 14px; font-weight: 800;")
        header_row.addWidget(header)
        header_row.addStretch(1)
        right.addLayout(header_row)

        stats = QHBoxLayout()
        stats.setSpacing(12)

        c1 = InfoCard("CPU", "steady", "#7dffb2")
        c2 = InfoCard("RAM", "ok", "#8fbdff")
        c3 = InfoCard("Queue", "3 tasks", "#ff6b9a")

        for c in (c1, c2, c3):
            c.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            c.setFixedHeight(120)

        c1.clicked.connect(lambda: self._status("Mixed: CPU card clicked"))
        c2.clicked.connect(lambda: self._status("Mixed: RAM card clicked"))
        c3.clicked.connect(lambda: self._status("Mixed: Queue card clicked"))

        stats.addWidget(c1)
        stats.addWidget(c2)
        stats.addWidget(c3)
        right.addLayout(stats)

        mini = QGroupBox("Quick note")
        mini_l = QHBoxLayout(mini)
        mini_l.setContentsMargins(12, 12, 12, 12)
        mini_l.setSpacing(10)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type something short...")
        self.btn_add = QPushButton("Add to table")
        self.btn_clear = QPushButton("Clear")

        mini_l.addWidget(self.input, 1)
        mini_l.addWidget(self.btn_add)
        mini_l.addWidget(self.btn_clear)

        right.addWidget(mini)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        self.text = QTextEdit()
        self.text.setPlaceholderText("This area changes depending on selected module...")
        splitter.addWidget(self.text)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Key", "Value"])
        self.table.horizontalHeader().setStretchLastSection(True)
        splitter.addWidget(self.table)

        splitter.setSizes([520, 360])
        right.addWidget(splitter, 1)

        root.addWidget(left_box)
        root.addLayout(right, 1)

        self.list.currentTextChanged.connect(self._module_changed)
        self.btn_add.clicked.connect(self._add_row)
        self.btn_clear.clicked.connect(self._clear_all)
        self.input.textChanged.connect(lambda: self._status("Mixed: typing note"))

        self._module_changed(self.list.currentItem().text())

    def _status(self, text: str):
        print(text)
        if self.on_status:
            self.on_status(text)

    def _module_changed(self, name: str):
        templates = {
            "Overview": "Overview mode:\n- Summary\n- KPIs\n- Quick actions",
            "Logs": "Logs mode:\n[12:01] init\n[12:02] stack switched\n[12:03] ok",
            "Notes": "Notes mode:\nWrite ideas here, keep it short & useful.",
            "Table": "Table mode:\nAdd rows using quick note input above.",
            "Export": "Export mode:\nPretend we generate a report :)"
        }
        self.text.setText(templates.get(name, ""))
        self._status("Mixed: module = " + name)

    def _add_row(self):
        val = self.input.text().strip()
        if not val:
            self._status("Mixed: nothing to add")
            return
        r = self.table.rowCount()
        self.table.insertRow(r)
        self.table.setItem(r, 0, QTableWidgetItem("item_" + str(r + 1)))
        self.table.setItem(r, 1, QTableWidgetItem(val))
        self.input.clear()
        self._status("Mixed: row added")

    def _clear_all(self):
        self.input.clear()
        self.text.clear()
        self.table.setRowCount(0)
        self._status("Mixed: cleared")
