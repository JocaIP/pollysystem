from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import Qt
from controllers.auth_controller import AuthController
from ui.windows.register_window import RegisterWindow
from ui.windows.dashboard_window import DashboardWindow


class LoginWindow(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('PlataformaVotacao — Login')
        self.setMinimumSize(520, 360)

        self.auth = AuthController()

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel('Entrar')
        title.setStyleSheet('font-size:20px;font-weight:600')
        layout.addWidget(title)

        self.email = QLineEdit()
        self.email.setPlaceholderText('email@example.com')
        layout.addWidget(self.email)

        self.senha = QLineEdit()
        self.senha.setPlaceholderText('senha')
        self.senha.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.senha)

        btn_login = QPushButton('Login')
        btn_login.clicked.connect(self.on_login)
        layout.addWidget(btn_login)

        btn_register = QPushButton('Criar conta')
        btn_register.clicked.connect(self.open_register)
        layout.addWidget(btn_register)

        self.setLayout(layout)

    def on_login(self):
        email = self.email.text().strip()
        senha = self.senha.text().strip()
        if not email or not senha:
            QMessageBox.warning(self, 'Login', 'Email e senha são obrigatórios')
            return
        try:
            res = self.auth.login(email, senha)
            user = res.get('user')
            # Open dashboard
            self.dashboard = DashboardWindow(current_user=user)
            self.dashboard.show()
            self.close()
        except Exception as e:
            QMessageBox.critical(self, 'Erro', str(e))

    def open_register(self):
        dlg = RegisterWindow(self)
        dlg.exec()
