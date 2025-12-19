from typing import Callable, Optional
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFormLayout, QLineEdit,
    QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit, QPushButton, QTextEdit,
    QGroupBox
)
from PyQt6.QtCore import QDate


class FormPage(QWidget):
    def __init__(self, on_status: Optional[Callable[[str], None]] = None):
        super().__init__()
        self.on_status = on_status

        root = QVBoxLayout(self)
        root.setContentsMargins(14, 10, 14, 14)
        root.setSpacing(12)

        header = QLabel("Form page - QFormLayout + summary")
        header.setStyleSheet("font-size: 14px; font-weight: 800;")
        root.addWidget(header)

        box = QGroupBox("Profile builder")
        root.addWidget(box, 1)

        box_l = QVBoxLayout(box)
        box_l.setContentsMargins(14, 14, 14, 14)
        box_l.setSpacing(10)

        form = QFormLayout()
        form.setHorizontalSpacing(14)
        form.setVerticalSpacing(10)

        self.name = QLineEdit()
        self.nick = QLineEdit()

        self.role = QComboBox()
        self.role.addItems(["Student", "Developer", "Designer", "Other"])

        self.age = QSpinBox()
        self.age.setRange(10, 90)
        self.age.setValue(19)

        self.rating = QDoubleSpinBox()
        self.rating.setRange(0.0, 10.0)
        self.rating.setSingleStep(0.5)
        self.rating.setValue(7.5)

        self.date = QDateEdit()
        self.date.setCalendarPopup(True)
        self.date.setDate(QDate.currentDate())

        form.addRow("Full name:", self.name)
        form.addRow("Nickname:", self.nick)
        form.addRow("Role:", self.role)
        form.addRow("Age:", self.age)
        form.addRow("Self rating:", self.rating)
        form.addRow("Start date:", self.date)

        box_l.addLayout(form)

        actions = QHBoxLayout()
        actions.setSpacing(10)

        self.btn_fill = QPushButton("Auto-fill")
        self.btn_clear = QPushButton("Clear")
        self.btn_make = QPushButton("Build summary")

        actions.addWidget(self.btn_fill)
        actions.addWidget(self.btn_clear)
        actions.addStretch(1)
        actions.addWidget(self.btn_make)

        box_l.addLayout(actions)

        self.out = QTextEdit()
        self.out.setPlaceholderText("Summary will appear here...")
        self.out.setMinimumHeight(140)
        box_l.addWidget(self.out)

        self.btn_fill.clicked.connect(self._fill)
        self.btn_clear.clicked.connect(self._clear)
        self.btn_make.clicked.connect(self._build)

        # live status
        self.name.textChanged.connect(lambda: self._status("Form: editing name"))
        self.nick.textChanged.connect(lambda: self._status("Form: editing nickname"))
        self.role.currentTextChanged.connect(lambda t: self._status("Form: role = " + t))

    def _status(self, text: str):
        print(text)
        if self.on_status:
            self.on_status(text)

    def _fill(self):
        self.name.setText("Volodymyr H.")
        self.nick.setText("xq")
        self.role.setCurrentIndex(1)
        self.age.setValue(19)
        self.rating.setValue(8.0)
        self._status("Form: auto-fill applied")

    def _clear(self):
        self.name.clear()
        self.nick.clear()
        self.role.setCurrentIndex(0)
        self.age.setValue(19)
        self.rating.setValue(7.5)
        self.out.clear()
        self._status("Form: cleared")

    def _build(self):
        nm = self.name.text().strip()
        nk = self.nick.text().strip()

        warnings = []
        if len(nm) < 3:
            warnings.append("- Name looks too short")
        if len(nk) < 2:
            warnings.append("- Nickname is empty-ish")

        warn_txt = ("\n".join(warnings) + "\n\n") if warnings else ""

        txt = (
            f"{warn_txt}"
            f"Name: {nm or '-'}\n"
            f"Nick: {nk or '-'}\n"
            f"Role: {self.role.currentText()}\n"
            f"Age: {self.age.value()}\n"
            f"Rating: {self.rating.value():.1f}/10\n"
            f"Start date: {self.date.date().toString('yyyy-MM-dd')}\n"
        )
        self.out.setText(txt)
        self._status("Form: summary built")
