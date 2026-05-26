from math import ceil
from PySide6.QtWidgets import QDialog, QHBoxLayout, QListWidget, QVBoxLayout, QLabel, QPushButton, QWidget, QLineEdit, QComboBox, QHBoxLayout
from controllers.poll_controller import PollController
from controllers.vote_controller import VoteController
from ui.windows.results_window import ResultsWindow
from ui.windows.vote_window import VoteWindow


class PollsWindow(QDialog):
    def __init__(self, current_user=None, parent=None):
        super().__init__(parent)
        self.current_user = current_user
        self.poll_ctrl = PollController()
        self.vote_ctrl = VoteController()
        self.setWindowTitle('Todas as Enquetes')
        self.setMinimumSize(800, 480)

        main = QHBoxLayout()

        left = QVBoxLayout()
        # top controls: search + state filter
        top_controls = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText('Buscar por título ou descrição')
        self.state_combo = QComboBox()
        self.state_combo.addItem('Todas', 'todas')
        self.state_combo.addItem('Abertas', 'abertas')
        self.state_combo.addItem('Fechadas', 'fechadas')
        self.state_combo.addItem('Rascunho', 'rascunho')
        top_controls.addWidget(self.search_input)
        top_controls.addWidget(self.state_combo)
        left.addLayout(top_controls)

        self.polls_list = QListWidget()
        left.addWidget(self.polls_list)
        btn_refresh = QPushButton('Atualizar')
        left.addWidget(btn_refresh)
        left_widget = QWidget()
        left_widget.setLayout(left)
        main.addWidget(left_widget, 1)

        right = QVBoxLayout()
        self.title_lbl = QLabel('<b>Selecione uma enquete</b>')
        right.addWidget(self.title_lbl)
        self.desc_lbl = QLabel('')
        self.desc_lbl.setWordWrap(True)
        right.addWidget(self.desc_lbl)
        self.estado_lbl = QLabel('')
        right.addWidget(self.estado_lbl)
        right.addWidget(QLabel('Opções:'))
        self.options_list = QListWidget()
        right.addWidget(self.options_list)
        self.btn_view_results = QPushButton('Ver Resultados')
        self.btn_open_vote = QPushButton('Abrir Votação')
        right.addWidget(self.btn_view_results)
        right.addWidget(self.btn_open_vote)
        right_widget = QWidget()
        right_widget.setLayout(right)
        main.addWidget(right_widget, 2)

        self.setLayout(main)

        btn_refresh.clicked.connect(self.refresh_polls)
        self.search_input.textChanged.connect(self.apply_filters)
        self.state_combo.currentIndexChanged.connect(self.apply_filters)
        self.polls_list.currentItemChanged.connect(self.on_select)
        self.btn_view_results.clicked.connect(self.on_view_results)
        self.btn_open_vote.clicked.connect(self.on_open_vote)

        # pagination
        self.page_size = 10
        self.current_page = 1
        self._filtered = []

        self.refresh_polls()

    def refresh_polls(self):
        self._polls = self.poll_ctrl.list_polls()
        self.apply_filters()

    def apply_filters(self):
        term = self.search_input.text().strip().lower() if hasattr(self, 'search_input') else ''
        state_sel = self.state_combo.currentData() if hasattr(self, 'state_combo') else 'todas'
        # filter by state
        def state_matches(p):
            if not state_sel or state_sel == 'todas':
                return True
            st = state_sel
            if st == 'abertas':
                return p.estado.lower() == 'aberta'
            if st == 'fechadas':
                return p.estado.lower() in ('encerrada', 'fechada')
            if st == 'rascunho':
                return p.estado.lower() == 'rascunho'
            return True

        filtered = [p for p in self._polls if state_matches(p) and (not term or term in p.titulo.lower() or term in (p.descricao or '').lower())]
        self._filtered = filtered
        # reset to first page when filters change
        self.current_page = 1
        self._update_page()

    def _update_page(self):
        self.polls_list.clear()
        total = len(self._filtered)
        if total == 0:
            return
        pages = max(1, ceil(total / self.page_size))
        if self.current_page > pages:
            self.current_page = pages
        start = (self.current_page - 1) * self.page_size
        end = start + self.page_size
        for p in self._filtered[start:end]:
            self.polls_list.addItem(f'{p.id} — {p.titulo} [{p.estado}]')

    def on_select(self, current, previous):
        if not current:
            self.title_lbl.setText('<b>Selecione uma enquete</b>')
            self.desc_lbl.setText('')
            self.estado_lbl.setText('')
            self.options_list.clear()
            return
        try:
            text = current.text()
            pid = int(text.split('—', 1)[0].strip())
            p = self.poll_ctrl.get_poll(pid)
            self.show_details(p)
        except Exception:
            self.title_lbl.setText('Erro ao carregar enquete')

    def show_details(self, p):
        self.current_poll = p
        self.title_lbl.setText(f'<b>{p.titulo}</b>')
        self.desc_lbl.setText(p.descricao or '')
        self.estado_lbl.setText(f'Estado: {p.estado}')
        self.options_list.clear()
        for o in p.opcoes:
            self.options_list.addItem(f'{o.id} — {o.texto}')

    def on_view_results(self):
        if not getattr(self, 'current_poll', None):
            return
        res = self.vote_ctrl.results(self.current_poll.id)
        dlg = ResultsWindow(self.current_poll, res, parent=self)
        dlg.exec()

    def on_open_vote(self):
        if not getattr(self, 'current_poll', None):
            return
        vw = VoteWindow(current_user=self.current_user, initial_poll=self.current_poll, parent=self)
        vw.show()
