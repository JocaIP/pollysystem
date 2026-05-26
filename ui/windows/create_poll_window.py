from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QComboBox, QApplication
from controllers.poll_controller import PollController
from ui.widgets.loader import LoaderDialog
from ui.widgets.toast import Toast


class CreatePollWindow(QDialog):
    def __init__(self, current_user, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Criar Enquete')
        self.setMinimumSize(480, 320)
        self.poll_ctrl = PollController()
        self.current_user = current_user

        layout = QVBoxLayout()
        layout.addWidget(QLabel('Título'))
        self.titulo = QLineEdit()
        layout.addWidget(self.titulo)

        layout.addWidget(QLabel('Descrição'))
        self.descr = QLineEdit()
        layout.addWidget(self.descr)

        layout.addWidget(QLabel('Opções (separadas por vírgula)'))
        self.opcoes = QLineEdit()
        layout.addWidget(self.opcoes)

        layout.addWidget(QLabel('Estado inicial'))
        self.estado_combo = QComboBox()
        # display text, userData stores service state string
        self.estado_combo.addItem('Aberta', 'aberta')
        self.estado_combo.addItem('Fechada', 'encerrada')
        layout.addWidget(self.estado_combo)

        btn = QPushButton('Criar')
        btn.clicked.connect(self.on_create)
        layout.addWidget(btn)

        self.setLayout(layout)

    def on_create(self):
        titulo = self.titulo.text().strip()
        descr = self.descr.text().strip()
        opcs = [s.strip() for s in self.opcoes.text().split(',') if s.strip()]
        if not titulo or len(opcs) < 2:
            QMessageBox.warning(self, 'Criar', 'Título e pelo menos 2 opções são necessários')
            return
        user_id = self.current_user.id if self.current_user else 0
        try:
            estado = self.estado_combo.currentData()
            loader = LoaderDialog(self, 'Criando enquete...')
            loader.show()
            QApplication.processEvents()
            poll = self.poll_ctrl.create_poll_with_state(titulo, descr, user_id, opcs, estado)
            loader.close()
            Toast('Enquete criada com sucesso', parent=self).show_toast()
            self.accept()
        except Exception as e:
            try:
                loader.close()
            except Exception:
                pass
            Toast(f'Erro: {e}', parent=self).show_toast()
