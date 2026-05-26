#!/usr/bin/env python3
import sys
from PySide6.QtWidgets import QApplication
from ui.windows.login_window import LoginWindow
import pathlib


def load_qss():
    qfile = pathlib.Path(__file__).resolve().parent / "ui" / "styles" / "dark.qss"
    if qfile.exists():
        return qfile.read_text(encoding='utf-8')
    return ""


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PlataformaVotacao Desktop")
    qss = load_qss()
    if qss:
        app.setStyleSheet(qss)
    win = LoginWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
