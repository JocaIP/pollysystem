from PySide6.QtWidgets import QWidget, QLabel, QApplication
from PySide6.QtCore import Qt, QTimer, QPropertyAnimation


class Toast(QWidget):
    def __init__(self, message: str, duration: int = 2200, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.duration = duration

        self.label = QLabel(message, self)
        self.label.setObjectName('toastLabel')
        self.label.setStyleSheet('')
        self.label.adjustSize()
        self.resize(self.label.size())

    def show_toast(self):
        # position near bottom-center of parent or screen
        parent = self.parent()
        if parent:
            geo = parent.geometry()
            x = geo.x() + (geo.width() - self.width()) // 2
            y = geo.y() + geo.height() - self.height() - 36
        else:
            screen = QApplication.primaryScreen().availableGeometry()
            x = screen.x() + (screen.width() - self.width()) // 2
            y = screen.y() + screen.height() - self.height() - 36
        self.move(int(x), int(y))

        self.setWindowOpacity(0.0)
        super().show()
        self._anim = QPropertyAnimation(self, b'windowOpacity')
        self._anim.setDuration(220)
        self._anim.setStartValue(0.0)
        self._anim.setEndValue(1.0)
        self._anim.start()

        QTimer.singleShot(self.duration, self._close_with_fade)

    def _close_with_fade(self):
        self._anim2 = QPropertyAnimation(self, b'windowOpacity')
        self._anim2.setDuration(220)
        self._anim2.setStartValue(1.0)
        self._anim2.setEndValue(0.0)
        self._anim2.start()
        self._anim2.finished.connect(self.close)
