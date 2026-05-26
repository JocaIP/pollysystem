from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from controllers.auth_controller import AuthController


class RegisterWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Registrar nova conta')
        self.setMinimumSize(480, 320)
        self.auth = AuthController()

        layout = QVBoxLayout()
        layout.setContentsMargins(18, 18, 18, 18)

        layout.addWidget(QLabel('Nome'))
        self.nome = QLineEdit()
        layout.addWidget(self.nome)

        layout.addWidget(QLabel('Email'))
        self.email = QLineEdit()
        layout.addWidget(self.email)

        layout.addWidget(QLabel('Senha'))
        self.senha = QLineEdit()
        self.senha.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.senha)

        btn = QPushButton('Registrar')
        btn.clicked.connect(self.on_register)
        layout.addWidget(btn)

        self.setLayout(layout)

    def on_register(self):
        nome = self.nome.text().strip()
        email = self.email.text().strip()
        senha = self.senha.text().strip()
        if not nome or not email or not senha:
            QMessageBox.warning(self, 'Registrar', 'Todos os campos são obrigatórios')
            return
        try:
            user = self.auth.register(nome, email, senha)
            QMessageBox.information(self, 'Registrar', f'Usuário {user.id} registrado')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Erro', str(e))
