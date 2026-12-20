import sys
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QFileDialog, QMessageBox

app = QApplication(sys.argv)
window = uic.loadUi(str(Path(__file__).with_name("task_3_3.ui")))


def open_file():
    path, _ = QFileDialog.getOpenFileName(
        window, "Открыть файл", "", "Текстовые файлы (*.txt)"
    )
    if not path:
        return

    try:
        with open(path, encoding="utf-8") as file:
            window.text_edit.setPlainText(file.read())
    except (OSError, UnicodeError) as error:
        QMessageBox.critical(window, "Ошибка", f"Не удалось открыть файл:\n{error}")


def save_file():
    path, _ = QFileDialog.getSaveFileName(
        window, "Сохранить файл", "", "Текстовые файлы (*.txt)"
    )
    if not path:
        return

    if Path(path).suffix.lower() != ".txt":
        path += ".txt"

    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(window.text_edit.toPlainText())
    except OSError as error:
        QMessageBox.critical(window, "Ошибка", f"Не удалось сохранить файл:\n{error}")


window.open_btn.clicked.connect(open_file)
window.save_btn.clicked.connect(save_file)
window.show()
sys.exit(app.exec())    