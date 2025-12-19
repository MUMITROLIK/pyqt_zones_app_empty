from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QStackedLayout, QFrame, QLabel
from PyQt6.QtCore import Qt

from app.style import APP_QSS
from app.widgets.header import Header
from app.widgets.nav_bar import NavBar
from app.pages.grid_page import GridPage
from app.pages.form_page import FormPage
from app.pages.mixed_page import MixedPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zones UI - PyQt6 layouts demo")
        self.resize(1100, 720)
        self.setStyleSheet(APP_QSS)

        central = QWidget()
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self.header = Header()
        root.addWidget(self.header)

        sep = QFrame()
        sep.setObjectName("SeparatorLine")
        sep.setFixedHeight(1)
        root.addWidget(sep)

        self.nav = NavBar()
        root.addWidget(self.nav)

        # IMPORTANT: create status_line BEFORE pages (pages may call on_status in __init__)
        self.status_line = QLabel("Ready.")
        self.status_line.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.status_line.setStyleSheet("""
            padding: 10px 14px;
            color: rgba(232,233,238,0.70);
            background: rgba(255,255,255,0.03);
            border-top: 1px solid rgba(255,255,255,0.08);
        """)

        self.stack_host = QWidget()
        self.stack = QStackedLayout(self.stack_host)
        self.stack.setContentsMargins(0, 0, 0, 0)
        self.stack.setSpacing(0)

        # pages receive on_status callback
        self.page_grid = GridPage(on_status=self.set_status)
        self.page_form = FormPage(on_status=self.set_status)
        self.page_mix = MixedPage(on_status=self.set_status)

        self.stack.addWidget(self.page_grid)  # 0
        self.stack.addWidget(self.page_form)  # 1
        self.stack.addWidget(self.page_mix)   # 2

        root.addWidget(self.stack_host, 1)
        root.addWidget(self.status_line)

        self.nav.pageRequested.connect(self._go_page)
        self._go_page(0)

    def set_status(self, text: str):
        self.status_line.setText(text)

    def _go_page(self, idx: int):
        self.stack.setCurrentIndex(idx)
        names = {0: "Grid page", 1: "Form page", 2: "Mixed page"}
        self.set_status("Switched to: " + names.get(idx, str(idx)))
