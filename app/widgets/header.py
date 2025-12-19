from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QVBoxLayout, QFrame, QSpacerItem, QSizePolicy
from PyQt6.QtCore import Qt


class HeaderBlock(QFrame):
    def __init__(self, title: str, subtitle: str, color: str, fixed_w: int | None = None):
        super().__init__()
        self.setObjectName("HeaderBlock")

        if fixed_w is not None:
            self.setFixedWidth(fixed_w)

        root = QVBoxLayout(self)
        root.setContentsMargins(14, 12, 14, 12)
        root.setSpacing(2)

        t = QLabel(title)
        t.setStyleSheet("font-size: 14px; font-weight: 800;")
        s = QLabel(subtitle)
        s.setStyleSheet("color: rgba(232,233,238,0.70); font-size: 12px;")

        root.addWidget(t)
        root.addWidget(s)
        root.addStretch(1)

        # “плівка” з легким глоу ефектом
        self.setStyleSheet(f"""
        QFrame#HeaderBlock {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                        stop:0 rgba(255,255,255,0.06),
                                        stop:1 rgba(0,0,0,0.06));
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
        }}
        QFrame#HeaderBlock:hover {{
            border: 1px solid rgba(255,255,255,0.14);
        }}
        QLabel {{
            color: #e8e9ee;
        }}
        """)

        # тонка кольорова смуга зліва (не як у всіх)
        stripe = QFrame(self)
        stripe.setGeometry(10, 12, 4, 40)
        stripe.setStyleSheet(f"background: {color}; border-radius: 2px;")
        stripe.raise_()


class Header(QWidget):
    def __init__(self):
        super().__init__()

        root = QHBoxLayout(self)
        root.setContentsMargins(14, 14, 14, 10)
        root.setSpacing(10)

        left = HeaderBlock("ZONE A", "left / fixed", "#ff6b9a", fixed_w=220)
        mid = HeaderBlock("CONTROL CORE", "center / stretch", "#8fbdff", fixed_w=None)
        right = HeaderBlock("ZONE C", "right / compact", "#7dffb2", fixed_w=190)

        root.addWidget(left)
        root.addWidget(mid, 1)   # stretch
        root.addWidget(right)

        self.setMinimumHeight(92)
