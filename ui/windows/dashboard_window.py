from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QListWidget, QStackedWidget, QLabel, QFrame
from PySide6.QtCore import Qt
from ui.windows.create_poll_window import CreatePollWindow
from ui.windows.vote_window import VoteWindow
from controllers.poll_controller import PollController
from controllers.user_controller import UserController
from ui.widgets.toast import Toast


class DashboardWindow(QWidget):
    def __init__(self, current_user=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle('PlataformaVotacao — Dashboard')
        self.setMinimumSize(1000, 600)
        self.current_user = current_user

        main_layout = QHBoxLayout()
        self.sidebar = QFrame()
        self.sidebar.setObjectName('sidebar')
        side_layout = QVBoxLayout()
        side_layout.setContentsMargins(10, 10, 10, 10)

        # ordered nav: Cadastrar / Usuarios / Enquetes / Votar
        btn_cadastro = QPushButton('Cadastrar')
        btn_usuarios = QPushButton('Usuários')
        btn_enquetes = QPushButton('Enquetes')
        btn_votar = QPushButton('Votar')

        side_layout.addWidget(btn_cadastro)
        side_layout.addWidget(btn_usuarios)
        side_layout.addWidget(btn_enquetes)
        side_layout.addWidget(btn_votar)
        side_layout.addStretch()
        self.sidebar.setLayout(side_layout)

        self.stack = QStackedWidget()
        # pages
        self.page_cadastro = QLabel('Use a tela de cadastro para criar usuários.')
        # page_usuarios: list of users
        self.page_usuarios = QWidget()
        usuarios_layout = QVBoxLayout()
        self.users_list = QListWidget()
        usuarios_layout.addWidget(self.users_list)
        btn_refresh_users = QPushButton('Atualizar usuários')
        usuarios_layout.addWidget(btn_refresh_users)
        self.page_usuarios.setLayout(usuarios_layout)

        self.page_enquetes = QLabel('Enquetes: listar e criar')
        self.page_votar = VoteWindow(current_user=current_user)

        self.stack.addWidget(self.page_cadastro)
        self.stack.addWidget(self.page_usuarios)
        self.stack.addWidget(self.page_enquetes)
        self.stack.addWidget(self.page_votar)

        # connect nav
        btn_cadastro.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        btn_usuarios.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        btn_enquetes.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        btn_votar.clicked.connect(lambda: self.stack.setCurrentIndex(3))

        # enrich enquetes page with a create button and list
        enq_layout = QVBoxLayout()
        btn_create = QPushButton('Criar Enquete')
        btn_create.clicked.connect(self.open_create_poll)
        enq_layout.addWidget(btn_create)
        self.enquetes_list = QListWidget()
        enq_layout.addWidget(self.enquetes_list)
        self.page_enquetes.setLayout(enq_layout)

        # double click on poll to open vote view
        self.enquetes_list.itemDoubleClicked.connect(self.open_poll_in_vote)

        main_layout.addWidget(self.sidebar, 1)
        main_layout.addWidget(self.stack, 6)
        self.setLayout(main_layout)

        self.poll_ctrl = PollController()
        self.user_ctrl = UserController()
        self.refresh_polls()
        self.refresh_users()

        btn_refresh_users.clicked.connect(self.refresh_users)

    def refresh_polls(self):
        self.enquetes_list.clear()
        for p in self.poll_ctrl.list_polls():
            self.enquetes_list.addItem(f'{p.id} — {p.titulo} [{p.estado}]')

    def refresh_users(self):
        try:
            self.users_list.clear()
            users = self.user_ctrl.list_users()
            for u in users:
                self.users_list.addItem(f'{u.id} — {u.nome} <{u.email}>')
            Toast('Usuários atualizados', parent=self).show_toast()
        except Exception:
            # non-fatal: show placeholder
            self.users_list.addItem('Erro ao carregar usuários')
            Toast('Erro ao carregar usuários', parent=self).show_toast()

    def open_create_poll(self):
        dlg = CreatePollWindow(current_user=self.current_user, parent=self)
        if dlg.exec():
            self.refresh_polls()

    def open_poll_in_vote(self, item):
        # item text format: '{id} — {titulo} [{estado}]'
        try:
            text = item.text()
            poll_id = int(text.split('—', 1)[0].strip())
            poll = self.poll_ctrl.get_poll(poll_id)
            vw = VoteWindow(current_user=self.current_user, initial_poll=poll, parent=self)
            vw.show()
        except Exception:
            pass
