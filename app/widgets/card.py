from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QGraphicsOpacityEffect
from PyQt6.QtCore import pyqtSignal, Qt, QPropertyAnimation, QEasingCurve


class InfoCard(QWidget):
    clicked = pyqtSignal()

    def __init__(self, title: str, subtitle: str, accent: str = "#8fbdff"):
        super().__init__()
        self.setObjectName("InfoCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        root = QVBoxLayout(self)
        root.setContentsMargins(14, 14, 14, 14)
        root.setSpacing(10)

        self.title_lbl = QLabel(title)
        self.title_lbl.setStyleSheet("font-size: 15px; font-weight: 700;")

        self.sub_lbl = QLabel(subtitle)
        self.sub_lbl.setStyleSheet("color: rgba(232,233,238,0.72);")

        actions = QHBoxLayout()
        actions.setSpacing(8)

        self.btn = QPushButton("Open")
        self.btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn.clicked.connect(self._emit_click)

        dot = QLabel("●")
        dot.setStyleSheet(f"color: {accent}; font-size: 14px;")
        dot.setFixedWidth(14)

        actions.addWidget(dot)
        actions.addStretch(1)
        actions.addWidget(self.btn)

        root.addWidget(self.title_lbl)
        root.addWidget(self.sub_lbl)
        root.addStretch(1)
        root.addLayout(actions)

        self.setStyleSheet("""
        QWidget#InfoCard {
            background: #141826;
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
        }
        QWidget#InfoCard:hover {
            border: 1px solid rgba(143,189,255,0.30);
            background: #151b2a;
        }
        """)

        # flash effect: small opacity ping
        self._fx = QGraphicsOpacityEffect(self)
        self._fx.setOpacity(1.0)
        self.setGraphicsEffect(self._fx)

        self._anim = QPropertyAnimation(self._fx, b"opacity", self)
        self._anim.setDuration(220)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    def _emit_click(self):
        self.flash()
        self.clicked.emit()

    def flash(self):
        self._anim.stop()
        self._anim.setKeyValueAt(0.0, 1.0)
        self._anim.setKeyValueAt(0.45, 0.65)
        self._anim.setKeyValueAt(1.0, 1.0)
        self._anim.start()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._emit_click()
        super().mousePressEvent(event)
