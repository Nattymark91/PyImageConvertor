import os
from pathlib import Path
from PySide6.QtCore import QThread, Signal
from converter import convert_image_logic


class ConversionThread(QThread):
    progress = Signal(int)
    finished = Signal(int)
    error = Signal(str)

    def __init__(self, files, output_dir, target_ext, quality):
        super().__init__()
        self.files, self.output_dir = files, output_dir
        self.target_ext, self.quality = target_ext, quality

    def get_unique_path(self, directory, filename, extension):
        extension = extension.lstrip(".")
        path = os.path.join(directory, f"{filename}.{extension}")
        counter = 1
        while os.path.exists(path):
            path = os.path.join(directory, f"{filename} ({counter}).{extension}")
            counter += 1
        return path

    def run(self):
        for i, file_path in enumerate(self.files):
            try:
                stem = Path(file_path).stem
                ext = "jpg" if self.target_ext == "jpeg" else self.target_ext
                out = self.get_unique_path(self.output_dir, stem, ext)
                convert_image_logic(file_path, out, self.target_ext, self.quality)
                self.progress.emit(int((i + 1) / len(self.files) * 100))
            except Exception as e:
                self.error.emit(f"Ошибка: {str(e)}")
        self.finished.emit(len(self.files))
