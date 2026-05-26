from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QRadioButton, QButtonGroup
from controllers.poll_controller import PollController
from controllers.vote_controller import VoteController
from ui.windows.results_window import ResultsWindow
from ui.widgets.loader import LoaderDialog
from ui.widgets.toast import Toast
from PySide6.QtWidgets import QApplication


class VoteWindow(QWidget):
    def __init__(self, current_user=None, initial_poll=None, parent=None):
        super().__init__(parent)
        self.setMinimumSize(720, 420)
        self.poll_ctrl = PollController()
        self.vote_ctrl = VoteController()
        self.current_user = current_user

        layout = QVBoxLayout()
        layout.addWidget(QLabel('Buscar por id ou nome'))
        self.search = QLineEdit()
        layout.addWidget(self.search)
        btn = QPushButton('Buscar')
        btn.clicked.connect(self.on_search)
        layout.addWidget(btn)

        self.info = QLabel('Nenhuma enquete selecionada.')
        layout.addWidget(self.info)

        self.options_group = QButtonGroup(self)
        self.options_group.setExclusive(True)

        self.vote_btn = QPushButton('Votar')
        self.vote_btn.clicked.connect(self.on_vote)
        layout.addWidget(self.vote_btn)

        self.result_btn = QPushButton('Ver resultado')
        self.result_btn.clicked.connect(self.on_result)
        layout.addWidget(self.result_btn)

        self.setLayout(layout)
        self.current_poll = None
        if initial_poll:
            try:
                self.render_poll(initial_poll)
            except Exception:
                pass

    def on_search(self):
        term = self.search.text().strip()
        if not term:
            QMessageBox.warning(self, 'Buscar', 'Informe id ou texto para busca')
            return
        if term.isdigit():
            try:
                e = self.poll_ctrl.get_poll(int(term))
            except Exception:
                e = None
            if not e:
                QMessageBox.information(self, 'Buscar', 'Enquete não encontrada')
                return
            self.render_poll(e)
            return
        # search by title
        allp = self.poll_ctrl.list_polls()
        found = [p for p in allp if term.lower() in p.titulo.lower()]
        if not found:
            QMessageBox.information(self, 'Buscar', 'Nenhuma enquete encontrada')
            return
        self.render_poll(found[0])

    def render_poll(self, p):
        self.current_poll = p
        self.info.setText(f'<b>{p.titulo}</b> — {p.descricao}')
        # clear options
        for btn in self.options_group.buttons():
            self.options_group.removeButton(btn)
            btn.deleteLater()
        for o in p.opcoes:
            r = QRadioButton(f"{o.id}: {o.texto}")
            self.options_group.addButton(r, o.id)
            # insert before the vote button if possible, otherwise append
            try:
                idx = self.layout().indexOf(self.vote_btn)
                if idx is None or idx < 0:
                    self.layout().addWidget(r)
                else:
                    self.layout().insertWidget(idx, r)
            except Exception:
                self.layout().addWidget(r)

    def on_vote(self):
        if not self.current_poll:
            QMessageBox.warning(self, 'Votar', 'Selecione uma enquete antes')
            return
        checked = self.options_group.checkedId()
        if checked == -1:
            QMessageBox.warning(self, 'Votar', 'Selecione uma opção')
            return
        user_id = self.current_user.id if self.current_user else 0
        loader = LoaderDialog(self, 'Registrando voto...')
        loader.show()
        QApplication.processEvents()
        try:
            self.vote_ctrl.register_vote(self.current_poll.id, checked, user_id)
            loader.close()
            Toast('Voto registrado com sucesso', parent=self).show_toast()
        except Exception as e:
            try:
                loader.close()
            except Exception:
                pass
            Toast(f'Erro: {e}', parent=self).show_toast()

    def on_result(self):
        if not self.current_poll:
            QMessageBox.warning(self, 'Resultado', 'Selecione uma enquete antes')
            return
        loader = LoaderDialog(self, 'Carregando resultados...')
        loader.show()
        QApplication.processEvents()
        try:
            res = self.vote_ctrl.results(self.current_poll.id)
            loader.close()
            dlg = ResultsWindow(self.current_poll, res, parent=self)
            dlg.exec()
        except Exception as e:
            try:
                loader.close()
            except Exception:
                pass
            Toast(f'Erro ao carregar resultados: {e}', parent=self).show_toast()
