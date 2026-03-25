import ctypes
import os
import sys
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox, QWidget

from interface import build_ui
from styles import STYLE_SHEET
from worker import ConversionThread

if os.name == "nt":
    try:
        myappid = "imageconvertor.version.2026"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class AvifConverterApp(QWidget):
    def __init__(self):
        super().__init__()
        self.input_files = []
        self.anim_pos = 0.0
        self.thread = None

        self.setWindowTitle("Конвертор изображений")
        self.setFixedSize(550, 520)
        self.setStyleSheet(STYLE_SHEET)

        icon_path = resource_path("icon.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        build_ui(self)

        self.btn_open.clicked.connect(self.handle_open_files)
        self.btn_change_dir.clicked.connect(self.handle_change_dir)
        self.btn_run.clicked.connect(self.handle_run_conversion)
        self.slider_quality.valueChanged.connect(
            lambda v: self.label_q_val.setText(str(v))
        )

        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self.update_animation)
        self.anim_timer.start(30)

    def update_animation(self):
        if self.progress_bar.isVisible():
            self.anim_pos = (self.anim_pos + 0.02) % 1.0
            pos = self.anim_pos
            s, m, e = max(0.0, pos - 0.2), pos, min(1.0, pos + 0.2)

            style = (
                "QProgressBar::chunk { "
                "background: qlineargradient(x1:0, y1:0, x2:1, y2:0, "
                f"stop:0 #2eb85c, stop:{s:.3f} #2eb85c, "
                f"stop:{m:.3f} #aaffaa, stop:{e:.3f} #2eb85c, "
                "stop:1 #2eb85c); "
                "border-radius: 7px; margin: 2px; }"
            )
            self.progress_bar.setStyleSheet(style)

    def handle_open_files(self):
        file_filter = (
            "Images (*.avif *.heic *.jpg *.jpeg *.png *.webp *.ico *.icns *.bmp)"
        )
        files, _ = QFileDialog.getOpenFileNames(
            self, "Выберите изображения", str(Path.home() / "Pictures"), file_filter
        )
        if files:
            self.input_files = files
            self.label_info.setText(f"Выбрано файлов: {len(files)}")
            self.edit_output_path.setText(os.path.dirname(files[0]))
            self.btn_run.setEnabled(True)

    def handle_change_dir(self):
        curr_path = self.edit_output_path.text() or str(Path.home() / "Pictures")
        path = QFileDialog.getExistingDirectory(self, "Выберите папку", curr_path)
        if path:
            self.edit_output_path.setText(path)

    def handle_run_conversion(self):
        target_fmt = self.combo_format.currentText().lower().replace("jpg", "jpeg")

        self.btn_run.setEnabled(False)
        self.progress_bar.show()
        self.progress_bar.setValue(0)

        self.thread = ConversionThread(
            self.input_files,
            self.edit_output_path.text(),
            target_fmt,
            self.slider_quality.value(),
        )
        self.thread.progress.connect(self.progress_bar.setValue)
        self.thread.error.connect(lambda msg: QMessageBox.warning(self, "Ошибка", msg))
        self.thread.finished.connect(self.on_finished)
        self.thread.start()

    def on_finished(self, count):
        self.progress_bar.hide()
        self.label_info.setText(f"Готово. Обработано файлов: {count}")
        self.btn_run.setEnabled(True)
        self.input_files = []


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AvifConverterApp()
    window.show()
    sys.exit(app.exec())
