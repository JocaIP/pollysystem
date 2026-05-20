import requests
import json
import time
from datetime import datetime
import argparse
import sys

BASE_DEFAULT = "http://127.0.0.1:8000"

try:
    from colorama import init as colorama_init, Fore, Style
    colorama_init()
except Exception:
    class _C:
        RESET_ALL = ""
        BRIGHT = ""
    class _F:
        GREEN = ""
        YELLOW = ""
        RED = ""
        CYAN = ""
        MAGENTA = ""
    Fore = _F()
    Style = _C()


def color_status(code: int) -> str:
    if 200 <= code < 300:
        return Fore.GREEN
    if 300 <= code < 400:
        return Fore.YELLOW
    return Fore.RED


def show(resp):
    try:
        body = resp.json()
        pretty = json.dumps(body, ensure_ascii=False, indent=2)
    except Exception:
        pretty = resp.text
    status_color = color_status(resp.status_code)
    print(f"{Fore.CYAN}{resp.request.method} {resp.request.url}{Style.RESET_ALL} -> {status_color}{resp.status_code}{Style.RESET_ALL}")
    print(pretty)
    print()


def print_step(num: int, text: str):
    print(f"{Fore.MAGENTA}{Style.BRIGHT}{num}) {text}{Style.RESET_ALL}")


def print_banner():
    banner = r"""
  ____  _       _ _            ____            _   _             
 |  _ \| | ___ (_) |_ _   _   |  _ \ ___  __ _| |_| |_ ___  _ __ 
 | |_) | |/ _ \| | __| | | |  | |_) / _ \/ _` | __| __/ _ \| '__|
 |  __/| | (_) | | |_| |_| |  |  __/  __/ (_| | |_| || (_) | |   
 |_|   |_|\___/|_|\__|\__, |  |_|   \___|\__,_|\__|\__\___/|_|   
                      |___/                                        
"""
    print(Fore.CYAN + banner + Style.RESET_ALL)
    print(f"{Fore.YELLOW}Demo automática — PlataformaVotacao{Style.RESET_ALL}")
    print()


def run_demo(base: str, interactive: bool):
    print_banner()
    ts = datetime.now().strftime("%Y%m%d%H%M%S")
    if interactive:
        base = input(f"Base URL [{base}]: ").strip() or base
        email = input("Email (criar): ").strip() or f"demo{ts}@example.com"
        senha = input("Senha: ").strip() or "senha123"
        nome = input("Nome do usuário: ").strip() or "Demo User"
    else:
        email = f"demo{ts}@example.com"
        senha = "senha123"
        nome = "Demo User"

    headers = None

    # 1) Registrar credenciais
    print_step(1, "Registrando credenciais...")
    r = requests.post(f"{base}/auth/registrar", json={"email": email, "senha": senha})
    show(r)
    time.sleep(0.1)

    # 2) Login
    print_step(2, "Fazendo login...")
    r = requests.post(f"{base}/auth/login", json={"email": email, "senha": senha})
    show(r)
    if r.status_code != 200:
        raise SystemExit(Fore.RED + "Login falhou" + Style.RESET_ALL)
    token = r.json().get("token")
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    time.sleep(0.1)

    # 3) Criar usuário (perfil)
    print_step(3, "Criando usuário de demonstração...")
    r = requests.post(f"{base}/usuarios", json={"nome": nome, "email": f"user{ts}@example.com"}, headers=headers)
    show(r)
    user_id = r.json().get("id")
    time.sleep(0.1)

    # 4) Criar enquete
    print_step(4, "Criando enquete...")
    r = requests.post(
        f"{base}/enquetes",
        json={
            "titulo": "Qual sua linguagem favorita?",
            "descricao": "Escolha uma",
            "criador_id": user_id,
            "opcoes": ["Python", "Java"]
        },
        headers=headers,
    )
    show(r)
    enquete_id = r.json().get("id")
    time.sleep(0.1)

    # 5) Abrir enquete (estado -> aberta)
    print_step(5, "Abrindo enquete (estado -> aberta)...")
    r = requests.patch(f"{base}/enquetes/{enquete_id}/estado", json={"estado": "aberta"}, headers=headers)
    show(r)
    time.sleep(0.1)

    # 6) Votar
    print_step(6, "Registrando voto (opcao_id=1)...")
    r = requests.post(f"{base}/votos", json={"enquete_id": enquete_id, "opcao_id": 1, "usuario_id": user_id}, headers=headers)
    show(r)
    time.sleep(0.1)

    # 7) Resultado
    print_step(7, "Buscando resultado da enquete...")
    r = requests.get(f"{base}/votos/resultado/{enquete_id}", headers=headers)
    show(r)

    print(Fore.GREEN + "Demo concluída." + Style.RESET_ALL)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Demo run for PlataformaVotacao")
    parser.add_argument("-b", "--base", default=BASE_DEFAULT, help="Base URL da API (default: http://127.0.0.1:8000)")
    parser.add_argument("-i", "--interactive", action="store_true", help="Modo interativo para entrada de valores")
    args = parser.parse_args()
    try:
        run_demo(args.base, args.interactive)
    except KeyboardInterrupt:
        print(Fore.YELLOW + "Demo interrompida pelo usuário" + Style.RESET_ALL)
        sys.exit(1)
