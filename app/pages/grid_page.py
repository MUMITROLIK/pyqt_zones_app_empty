import random
from typing import Callable, Optional
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QGridLayout, QLabel, QHBoxLayout, QPushButton, QSpinBox
from app.widgets.card import InfoCard


class GridPage(QWidget):
    def __init__(self, on_status: Optional[Callable[[str], None]] = None):
        super().__init__()
        self.on_status = on_status

        root = QVBoxLayout(self)
        root.setContentsMargins(14, 10, 14, 14)
        root.setSpacing(12)

        top = QHBoxLayout()
        top.setSpacing(10)

        title = QLabel("Grid page - cards in a responsive grid")
        title.setStyleSheet("font-size: 14px; font-weight: 800;")

        self.cols = QSpinBox()
        self.cols.setRange(2, 5)
        self.cols.setValue(3)

        self.btn_regen = QPushButton("Regenerate")
        self.btn_shuffle = QPushButton("Shuffle accents")

        top.addWidget(title)
        top.addStretch(1)
        top.addWidget(QLabel("Cols:"))
        top.addWidget(self.cols)
        top.addWidget(self.btn_regen)
        top.addWidget(self.btn_shuffle)
        root.addLayout(top)

        self.grid = QGridLayout()
        self.grid.setHorizontalSpacing(12)
        self.grid.setVerticalSpacing(12)
        root.addLayout(self.grid, 1)

        self.items = []
        self._make_cards()

        self.cols.valueChanged.connect(self._relayout)
        self.btn_regen.clicked.connect(self._make_cards)
        self.btn_shuffle.clicked.connect(self._shuffle_accents)

    def _status(self, text: str):
        print(text)
        if self.on_status:
            self.on_status(text)

    def _clear_grid(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            w = item.widget()
            if w:
                w.setParent(None)

    def _make_cards(self):
        self.items.clear()
        self._clear_grid()

        accents = ["#8fbdff", "#ff6b9a", "#7dffb2", "#ffd37d", "#c79bff"]
        names = [
            "Telemetry", "User sessions", "Render queue", "Cache layer",
            "Background tasks", "Signals", "Layout engine", "Widgets"
        ]

        for i, n in enumerate(names):
            a = random.choice(accents)
            card = InfoCard(n, f"Card #{i+1} - click Open to ping", a)
            card.clicked.connect(lambda name=n: self._ping(name))
            self.items.append(card)

        self._relayout()
        self._status("Grid: cards regenerated")

    def _relayout(self):
        self._clear_grid()

        cols = self.cols.value()
        for idx, w in enumerate(self.items):
            r = idx // cols
            c = idx % cols
            self.grid.addWidget(w, r, c)

        self.grid.setRowStretch((len(self.items) // cols) + 1, 1)
        for c in range(cols):
            self.grid.setColumnStretch(c, 1)

        self._status("Grid: layout updated, cols = " + str(cols))

    def _shuffle_accents(self):
        accents = ["#8fbdff", "#ff6b9a", "#7dffb2", "#ffd37d", "#c79bff"]
        old = [(w.title_lbl.text(), w.sub_lbl.text()) for w in self.items]

        self.items = []
        self._clear_grid()

        for t, s in old:
            card = InfoCard(t, s, random.choice(accents))
            card.clicked.connect(lambda name=t: self._ping(name))
            self.items.append(card)

        self._relayout()
        self._status("Grid: accents shuffled")

    def _ping(self, name: str):
        self._status("Grid: clicked " + name)
