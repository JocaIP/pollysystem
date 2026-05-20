
import os
import sys
import subprocess
import time
from pathlib import Path
import requests
from PySide6.QtWidgets import QApplication, QMessageBox

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from app.client.qt_frontend import QtFrontend
SERVER_URL = 'http://localhost:8000'
CHECK_URL = SERVER_URL + '/docs'


def server_is_running() -> bool:
    try:
        response = requests.get(CHECK_URL, timeout=1)
        return response.ok
    except requests.RequestException:
        return False


def start_server_process() -> subprocess.Popen:
    env = os.environ.copy()
    env['PORT'] = '8000'
    env['SHOW_UI'] = 'false'
    server_path = ROOT_DIR / 'server.py'
    return subprocess.Popen(
        [sys.executable, str(server_path)],
        cwd=str(ROOT_DIR),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def wait_for_server(timeout_seconds: float = 10.0) -> bool:
    start = time.time()
    while time.time() - start < timeout_seconds:
        if server_is_running():
            return True
        time.sleep(0.3)
    return False


if __name__ == '__main__':
    server_process = None
    try:
        if not server_is_running():
            server_process = start_server_process()
            if not wait_for_server(12.0):
                raise RuntimeError('Não foi possível iniciar o servidor backend em http://localhost:8000')

        app = QApplication([])
        window = QtFrontend()
        window.show()
        exit_code = app.exec()
        sys.exit(exit_code)
    except Exception as exc:
        QMessageBox.critical(None, 'Erro', str(exc))
        if server_process:
            server_process.kill()
        sys.exit(1)
