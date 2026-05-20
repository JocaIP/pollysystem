import json
import requests
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QGroupBox,
    QMessageBox,
    QTabWidget,
)
from PySide6.QtCore import Qt


class QtFrontend(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Polly System - Qt Frontend')
        self.base_url = 'http://localhost:8000'
        self.token = ''
        self._apply_style()
        self._build_ui()

    def _apply_style(self):
        self.setStyleSheet(
            """
            QMainWindow {
                background: #0f172a;
                color: #e2e8f0;
            }
            QLabel {
                color: #e2e8f0;
                font-size: 13px;
            }
            QLineEdit, QTextEdit {
                background: #020617;
                color: #e2e8f0;
                border: 1px solid #334155;
                border-radius: 8px;
                padding: 6px;
            }
            QTabWidget::pane {
                border: 1px solid #334155;
                background: #0f172a;
            }
            QTabBar::tab {
                background: #1e293b;
                color: #cbd5e1;
                border: 1px solid #334155;
                padding: 10px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background: #2563eb;
                color: #ffffff;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2563eb, stop:1 #3b82f6);
                color: white;
                border-radius: 10px;
                padding: 10px 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3b82f6, stop:1 #60a5fa);
            }
            QPushButton:pressed {
                background: #1d4ed8;
            }
            QGroupBox {
                border: 1px solid #334155;
                border-radius: 10px;
                margin-top: 18px;
                padding: 12px;
                color: #e2e8f0;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 8px;
            }
            QMessageBox {
                background: #0f172a;
                color: #e2e8f0;
            }
            """
        )

    def _build_ui(self):
        container = QWidget()
        layout = QVBoxLayout(container)

        self.status_label = QLabel('Status: não autenticado')
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet('font-weight: bold; color: #60a5fa; font-size: 14px;')
        layout.addWidget(self.status_label)

        self.tabs = QTabWidget()
        self.tabs.addTab(self._build_auth_tab(), 'Autenticação')
        self.tabs.addTab(self._build_poll_tab(), 'Enquetes')
        self.tabs.addTab(self._build_vote_tab(), 'Votos')
        layout.addWidget(self.tabs)

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setMinimumHeight(180)
        self.output.setStyleSheet('background: #020617; color: #e2e8f0; border: 1px solid #475569;')
        layout.addWidget(self.output)

        self.setCentralWidget(container)
        self.resize(760, 760)

    def _build_auth_tab(self):
        auth_tab = QWidget()
        auth_layout = QVBoxLayout(auth_tab)

        form = QFormLayout()
        self.email_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.base_url_input = QLineEdit(self.base_url)

        form.addRow('Base URL', self.base_url_input)
        form.addRow('Email', self.email_input)
        form.addRow('Senha', self.password_input)

        auth_layout.addLayout(form)

        button_layout = QHBoxLayout()
        self.register_button = QPushButton('Registrar')
        self.login_button = QPushButton('Login')
        self.register_button.clicked.connect(self.register_user)
        self.login_button.clicked.connect(self.login_user)
        button_layout.addWidget(self.register_button)
        button_layout.addWidget(self.login_button)
        auth_layout.addLayout(button_layout)

        return auth_tab

    def _build_poll_tab(self):
        from PySide6.QtWidgets import QComboBox
        poll_tab = QWidget()
        poll_layout = QVBoxLayout(poll_tab)

        self.list_polls_button = QPushButton('Listar enquetes')
        self.list_polls_button.clicked.connect(self.list_polls)
        poll_layout.addWidget(self.list_polls_button)

        self.poll_list = QTextEdit()
        self.poll_list.setReadOnly(True)
        poll_layout.addWidget(self.poll_list)

        create_group = QGroupBox('Criar nova enquete')
        create_layout = QFormLayout(create_group)
        self.poll_title_input = QLineEdit()
        self.poll_description_input = QLineEdit()
        self.poll_creator_input = QLineEdit()
        self.poll_options_input = QLineEdit()
        self.poll_state_combo = QComboBox()
        self.poll_state_combo.addItems(["aberta", "encerrada"])
        create_layout.addRow('Título', self.poll_title_input)
        create_layout.addRow('Descrição', self.poll_description_input)
        create_layout.addRow('Criador ID', self.poll_creator_input)
        create_layout.addRow('Opções (sep. vírgula)', self.poll_options_input)
        create_layout.addRow('Estado inicial', self.poll_state_combo)
        self.create_poll_button = QPushButton('Criar enquete')
        self.create_poll_button.clicked.connect(self.create_poll)
        create_layout.addRow(self.create_poll_button)
        poll_layout.addWidget(create_group)

        return poll_tab

    def _build_vote_tab(self):
        vote_tab = QWidget()
        vote_layout = QVBoxLayout(vote_tab)

        vote_group = QGroupBox('Votar em enquete')
        vote_form = QFormLayout(vote_group)
        self.vote_poll_id_input = QLineEdit()
        self.vote_option_id_input = QLineEdit()
        self.vote_user_id_input = QLineEdit()
        vote_form.addRow('Enquete ID', self.vote_poll_id_input)
        vote_form.addRow('Opção ID', self.vote_option_id_input)
        vote_form.addRow('Usuário ID', self.vote_user_id_input)
        self.vote_button = QPushButton('Votar')
        self.vote_button.clicked.connect(self.vote)
        vote_form.addRow(self.vote_button)
        vote_layout.addWidget(vote_group)

        result_group = QGroupBox('Ver resultado')
        result_layout = QFormLayout(result_group)
        self.result_poll_id_input = QLineEdit()
        self.result_button = QPushButton('Ver resultados')
        self.result_button.clicked.connect(self.view_results)
        result_layout.addRow('Enquete ID', self.result_poll_id_input)
        result_layout.addRow(self.result_button)
        vote_layout.addWidget(result_group)

        return vote_tab

    def _update_status(self):
        if self.token:
            self.status_label.setText('Status: autenticado')
        else:
            self.status_label.setText('Status: não autenticado')

    def _current_base_url(self):
        return self.base_url_input.text().strip() or self.base_url
    def _api_url(self, path: str) -> str:
        base = self._current_base_url()
        return base.rstrip('/') + path

    def _print(self, message: str):
        self.output.append(message)

    def _show_error(self, title: str, message: str):
        QMessageBox.critical(self, title, message)

    def register_user(self):
        email = self.email_input.text().strip()
        senha = self.password_input.text().strip()
        if not email or not senha:
            self._show_error('Erro', 'Email e senha são obrigatórios para registrar.')
            return

        url = self._api_url('/auth/registrar')
        try:
            response = requests.post(url, json={'email': email, 'senha': senha}, timeout=10)
            if response.ok:
                self._print(f'Registrado com sucesso: {response.json()}')
            else:
                self._print(f'Erro ao registrar: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))

    def login_user(self):
        email = self.email_input.text().strip()
        senha = self.password_input.text().strip()
        if not email or not senha:
            self._show_error('Erro', 'Email e senha são obrigatórios para login.')
            return

        url = self._api_url('/auth/login')
        try:
            response = requests.post(url, json={'email': email, 'senha': senha}, timeout=10)
            if response.ok:
                data = response.json()
                token = data.get('token')
                if token:
                    self.token = token
                    self._update_status()
                    self._print('Login realizado com sucesso.')
                    return
                self._print(f'Falha no login: {data}')
            else:
                self._print(f'Erro ao logar: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))

    def list_polls(self):
        url = self._api_url('/enquetes')
        headers = {'Authorization': f'Bearer {self.token}'} if self.token else {}
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.ok:
                enquetes = response.json()
                if not enquetes:
                    self.poll_list.setPlainText('Nenhuma enquete encontrada.')
                    return
                lines = []
                for enquete in enquetes:
                    lines.append('─' * 80)
                    lines.append(f"ID: {enquete.get('id')}")
                    lines.append(f"Título: {enquete.get('titulo')}")
                    lines.append(f"Descrição: {enquete.get('descricao')}")
                    lines.append(f"Estado: {enquete.get('estado')}")
                    options = enquete.get('opcoes') or []
                    lines.append('Opções:')
                    for idx, opcao in enumerate(options, start=1):
                        lines.append(f"  {idx} - {opcao.get('texto')}")
                self.poll_list.setPlainText('\n'.join(lines))
            else:
                self._print(f'Erro ao listar enquetes: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))

    def create_poll(self):
        titulo = self.poll_title_input.text().strip()
        descricao = self.poll_description_input.text().strip()
        criador_id = self.poll_creator_input.text().strip()
        opcoes_raw = self.poll_options_input.text().strip()
        estado = self.poll_state_combo.currentText().strip()

        if not titulo or not criador_id or not opcoes_raw:
            self._show_error('Erro', 'Título, Criador ID e opções são obrigatórios.')
            return

        if not criador_id.isdigit():
            self._show_error('Erro', 'Criador ID deve ser um número.')
            return

        opcoes = [item.strip() for item in opcoes_raw.split(',') if item.strip()]
        if len(opcoes) < 2:
            self._show_error('Erro', 'Informe pelo menos duas opções separadas por vírgula.')
            return

        url = self._api_url('/enquetes')
        headers = {'Authorization': f'Bearer {self.token}'} if self.token else {}
        payload = {
            'titulo': titulo,
            'descricao': descricao,
            'criador_id': int(criador_id),
            'opcoes': opcoes,
            'estado': estado,
        }
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            if response.ok:
                self._print('Enquete criada com sucesso:')
                self._print(json.dumps(response.json(), indent=2, ensure_ascii=False))
                self.list_polls()
            else:
                self._print(f'Falha ao criar enquete: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))

    def vote(self):
        enquete_id = self.vote_poll_id_input.text().strip()
        opcao_id = self.vote_option_id_input.text().strip()
        usuario_id = self.vote_user_id_input.text().strip()

        if not enquete_id.isdigit() or not opcao_id.isdigit() or not usuario_id.isdigit():
            self._show_error('Erro', 'IDs devem ser números válidos.')
            return

        url = self._api_url('/votos')
        headers = {'Authorization': f'Bearer {self.token}'} if self.token else {}
        try:
            response = requests.post(
                url,
                json={
                    'enquete_id': int(enquete_id),
                    'opcao_id': int(opcao_id),
                    'usuario_id': int(usuario_id),
                },
                headers=headers,
                timeout=10,
            )
            if response.ok:
                self._print('Voto registrado com sucesso.')
                self._print(json.dumps(response.json(), indent=2, ensure_ascii=False))
            else:
                self._print(f'Erro ao votar: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))

    def view_results(self):
        enquete_id = self.result_poll_id_input.text().strip()
        if not enquete_id.isdigit():
            self._show_error('Erro', 'Enquete ID deve ser um número.')
            return

        url = self._api_url(f'/votos/resultado/{int(enquete_id)}')
        headers = {'Authorization': f'Bearer {self.token}'} if self.token else {}
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.ok:
                self._print('Resultado da enquete:')
                self._print(json.dumps(response.json(), indent=2, ensure_ascii=False))
            else:
                self._print(f'Erro ao buscar resultado: {response.status_code} {response.text}')
        except requests.exceptions.RequestException as error:
            self._show_error('Erro de conexão', str(error))


if __name__ == '__main__':
    app = QApplication([])
    window = QtFrontend()
    window.show()
    app.exec()
