from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QProgressBar, QApplication
from PySide6.QtCore import Qt


class LoaderDialog(QDialog):
    def __init__(self, parent=None, message: str = 'Carregando...'):
        super().__init__(parent)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setModal(True)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel(message)
        self.label.setObjectName('loaderLabel')
        self.progress = QProgressBar()
        self.progress.setRange(0, 0)  # indeterminate

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.progress)
        layout.setContentsMargins(12, 12, 12, 12)
        self.setLayout(layout)
        self.setFixedSize(260, 84)

    def center_over_parent(self):
        parent = self.parent()
        if parent:
            geo = parent.geometry()
            x = geo.x() + (geo.width() - self.width()) // 2
            y = geo.y() + (geo.height() - self.height()) // 2
        else:
            screen = QApplication.primaryScreen().availableGeometry()
            x = screen.x() + (screen.width() - self.width()) // 2
            y = screen.y() + (screen.height() - self.height()) // 2
        self.move(int(x), int(y))

    def show(self):
        self.center_over_parent()
        super().show()
