# PyImageConverter

**PyImageConverter** — это десктопное приложение для пакетной конвертации изображений, разработанное на Python. Программа поддерживает современные форматы (AVIF, HEIC) и создание иконок.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-9400D3?style=for-the-badge&logo=python&logoColor=white)

---

## Основные возможности

* **Широкая поддержка форматов:**
    * Чтение и сохранение: `AVIF`, `HEIC`, `WEBP`, `JPEG`, `PNG`, `BMP`
    * Создание иконок: `ICO` (с поддержкой слоев от 16px до 256px), `ICNS`
* **Умная конвертация:** Автоматическое наложение прозрачных изображений на белый фон при сохранении в форматы без альфа-канала (JPEG, BMP).
* **Современный интерфейс:** Темная тема, анимация прогресса и интуитивно понятное управление.

## Установка зависимостей
Рекомендуется использовать виртуальное окружение

<details>
<summary>Linux / macOS</summary>

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

</details>

<details>
<summary>Windows</summary>

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

</details>

## Запуск

```bash
python main.py
```
