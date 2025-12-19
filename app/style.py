APP_QSS = """
QMainWindow {
    background: #0f1115;
}

QLabel {
    color: #e8e9ee;
    font-size: 13px;
}

QPushButton {
    color: #e8e9ee;
    background: #1a1e27;
    border: 1px solid rgba(255,255,255,0.08);
    padding: 10px 14px;
    border-radius: 14px;
}

QPushButton:hover {
    background: #222838;
    border: 1px solid rgba(255,255,255,0.14);
}

QPushButton:pressed {
    background: #141826;
}

QPushButton:checked {
    background: #2a3350;
    border: 1px solid rgba(255,255,255,0.20);
}

QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QDateEdit, QTextEdit {
    color: #e8e9ee;
    background: #151923;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 8px 10px;
}

QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QDateEdit:focus, QTextEdit:focus {
    border: 1px solid rgba(143,189,255,0.45);
}

QGroupBox {
    color: #e8e9ee;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    margin-top: 12px;
    padding: 12px;
}

QGroupBox:title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 8px;
    color: rgba(232,233,238,0.9);
}

QTableWidget {
    background: #121620;
    color: #e8e9ee;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    gridline-color: rgba(255,255,255,0.06);
}

QHeaderView::section {
    background: #1a1f2c;
    color: #e8e9ee;
    border: none;
    padding: 8px;
}

QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 6px 4px 6px 4px;
}
QScrollBar::handle:vertical {
    background: rgba(255,255,255,0.14);
    border-radius: 5px;
    min-height: 30px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QFrame#SeparatorLine {
    background: rgba(255,255,255,0.08);
}
"""
