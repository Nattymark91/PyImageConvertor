STYLE_SHEET = """
QWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1e1e2f, stop:1 #2d2d44);
    color: #ffffff;
    font-family: 'Segoe UI', sans-serif;
    font-size: 14px;
    outline: none;
}

QLabel, QFrame, #container_widget { 
    background: transparent; 
}

QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #34d06c, stop:1 #24924c);
    border: 1px solid #1e7a40;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #3ee67a, stop:1 #2eb85c);
}

QPushButton:disabled {
    background: #3a3a4a;
    border: 1px solid #2a2a3a;
    color: #777777;
}

QSlider { background: transparent; }
QSlider::groove:horizontal {
    height: 4px;
    background: rgba(255, 255, 255, 40);
    border-radius: 2px;
}
QSlider::handle:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #3ee67a, stop:1 #2eb85c);
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
    border: 1px solid #1e7a40;
}

QComboBox {
    background-color: #3e3e5e;
    border: 1px solid #5e5e7e;
    border-radius: 8px;
    padding-left: 15px;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 80px; 
    border-left: 1px solid #5e5e7e;
    border-top-right-radius: 8px;
    border-bottom-right-radius: 8px;
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4e4e6e, stop:1 #3e3e5e);
}

QComboBox::down-arrow { image: none; }

QComboBox QAbstractItemView {
    background-color: #2d2d44;
    border: 1px solid #5e5e7e;
    border-radius: 10px;
    selection-background-color: #2eb85c;
}

QLineEdit {
    background-color: rgba(62, 62, 94, 150);
    border: 1px solid #5e5e7e;
    border-radius: 8px;
    padding: 6px;
}

QProgressBar {
    border: 1px solid #3e3e5e;
    border-radius: 10px;
    text-align: center;
    background-color: #1a1a2e;
}
"""
