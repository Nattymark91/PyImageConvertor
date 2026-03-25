from PySide6.QtWidgets import (
    QVBoxLayout,
    QPushButton,
    QLabel,
    QComboBox,
    QProgressBar,
    QSlider,
    QHBoxLayout,
    QLineEdit,
    QFrame,
)
from PySide6.QtCore import Qt


def build_ui(window):
    main_layout = QVBoxLayout(window)
    main_layout.setContentsMargins(35, 35, 35, 35)
    main_layout.setSpacing(12)

    window.label_info = QLabel("Выберите файлы для начала работы")
    window.label_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
    window.label_info.setStyleSheet("font-size: 16px; font-weight: 500;")
    main_layout.addWidget(window.label_info)

    window.btn_open = QPushButton("Выбрать изображения")
    window.btn_open.setFixedHeight(40)
    main_layout.addWidget(window.btn_open)

    main_layout.addWidget(QLabel("Сохранить в папку:"))
    path_widget = QFrame()
    path_layout = QHBoxLayout(path_widget)
    path_layout.setContentsMargins(0, 0, 0, 0)
    window.edit_output_path = QLineEdit()
    window.edit_output_path.setFixedHeight(35)
    path_layout.addWidget(window.edit_output_path)

    window.btn_change_dir = QPushButton("Обзор")
    window.btn_change_dir.setFixedWidth(80)
    window.btn_change_dir.setFixedHeight(35)
    path_layout.addWidget(window.btn_change_dir)
    main_layout.addWidget(path_widget)

    main_layout.addWidget(QLabel("Формат конвертации:"))
    window.combo_format = QComboBox()
    window.combo_format.setFixedHeight(35)
    window.combo_format.addItems(
        ["JPEG", "PNG", "WEBP", "AVIF", "HEIC", "ICO", "ICNS", "BMP"]
    )

    window.btn_label = QLabel("ВЫБРАТЬ", window.combo_format)
    window.btn_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
    palette = window.btn_label.palette()
    palette.setColor(window.btn_label.foregroundRole(), Qt.GlobalColor.white)
    window.btn_label.setPalette(palette)
    window.btn_label.setGeometry(412, 8, 60, 20)
    main_layout.addWidget(window.combo_format)

    quality_container = QFrame()
    q_box = QVBoxLayout(quality_container)
    q_box.setContentsMargins(0, 0, 0, 0)
    header_q = QHBoxLayout()
    header_q.addWidget(QLabel("Качество:"))
    window.label_q_val = QLabel("90")
    window.label_q_val.setStyleSheet("color: #3ee67a; font-weight: bold;")
    header_q.addWidget(window.label_q_val)
    q_box.addLayout(header_q)

    window.slider_quality = QSlider(Qt.Orientation.Horizontal)
    window.slider_quality.setRange(1, 100)
    window.slider_quality.setValue(90)
    q_box.addWidget(window.slider_quality)
    main_layout.addWidget(quality_container)

    window.progress_container = QFrame()
    window.progress_container.setFixedHeight(40)
    prog_layout = QVBoxLayout(window.progress_container)
    prog_layout.setContentsMargins(0, 0, 0, 0)

    window.progress_bar = QProgressBar()
    window.progress_bar.hide()

    prog_layout.addWidget(window.progress_bar)
    main_layout.addWidget(window.progress_container)

    window.btn_run = QPushButton("НАЧАТЬ ОБРАБОТКУ")
    window.btn_run.setFixedHeight(50)
    window.btn_run.setEnabled(False)
    main_layout.addWidget(window.btn_run)
