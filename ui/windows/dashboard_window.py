from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QListWidget, QStackedWidget, QLabel, QFrame, QLineEdit, QComboBox
from PySide6.QtCore import Qt
from ui.windows.create_poll_window import CreatePollWindow
from ui.windows.vote_window import VoteWindow
from ui.windows.polls_window import PollsWindow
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

        # enrich enquetes page with search/filter, create button and list
        enq_layout = QVBoxLayout()
        # top controls: search + state filter
        top = QHBoxLayout()
        self.enq_search = QLineEdit()
        self.enq_search.setPlaceholderText('Buscar enquetes por título ou descrição')
        self.enq_state = QComboBox()
        self.enq_state.addItem('Todas', 'todas')
        self.enq_state.addItem('Abertas', 'abertas')
        self.enq_state.addItem('Fechadas', 'fechadas')
        self.enq_state.addItem('Rascunho', 'rascunho')
        top.addWidget(self.enq_search)
        top.addWidget(self.enq_state)
        enq_layout.addLayout(top)

        btn_create = QPushButton('Criar Enquete')
        btn_create.clicked.connect(self.open_create_poll)
        enq_layout.addWidget(btn_create)
        btn_view_all = QPushButton('Ver todas as enquetes')
        enq_layout.addWidget(btn_view_all)
        self.enquetes_list = QListWidget()
        enq_layout.addWidget(self.enquetes_list)
        self.page_enquetes.setLayout(enq_layout)

        # wire search/filter
        self.enq_search.textChanged.connect(self.filter_enquetes)
        self.enq_state.currentIndexChanged.connect(self.filter_enquetes)

        btn_view_all.clicked.connect(self.open_all_polls)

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
        # initial populate of enquetes list
        self.filter_enquetes()

    def refresh_polls(self):
        self.enquetes_list.clear()
        for p in self.poll_ctrl.list_polls():
            self.enquetes_list.addItem(f'{p.id} — {p.titulo} [{p.estado}]')

    def filter_enquetes(self):
        term = self.enq_search.text().strip().lower() if hasattr(self, 'enq_search') else ''
        state_sel = self.enq_state.currentData() if hasattr(self, 'enq_state') else 'todas'
        self.enquetes_list.clear()
        for p in self.poll_ctrl.list_polls():
            if state_sel and state_sel != 'todas':
                if state_sel == 'abertas' and p.estado.lower() != 'aberta':
                    continue
                if state_sel == 'fechadas' and p.estado.lower() not in ('encerrada', 'fechada'):
                    continue
                if state_sel == 'rascunho' and p.estado.lower() != 'rascunho':
                    continue
            if term and term not in p.titulo.lower() and term not in (p.descricao or '').lower():
                continue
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

    def open_all_polls(self):
        dlg = PollsWindow(current_user=self.current_user, parent=self)
        dlg.exec()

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
