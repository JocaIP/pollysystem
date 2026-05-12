import requests
import json
import time
from datetime import datetime

BASE = "http://127.0.0.1:8000"


def show(resp):
    try:
        body = resp.json()
    except Exception:
        body = resp.text
    print(f"{resp.request.method} {resp.request.url} -> {resp.status_code}\n{json.dumps(body, ensure_ascii=False, indent=2)}\n")


if __name__ == "__main__":
    ts = datetime.now().strftime("%Y%m%d%H%M%S")
    email = f"demo{ts}@example.com"
    senha = "senha123"

    # 1) Registrar credenciais
    print("1) Registrando credenciais...")
    r = requests.post(f"{BASE}/auth/registrar", json={"email": email, "senha": senha})
    show(r)
    time.sleep(0.1)

    # 2) Login
    print("2) Fazendo login...")
    r = requests.post(f"{BASE}/auth/login", json={"email": email, "senha": senha})
    show(r)
    if r.status_code != 200:
        raise SystemExit("Login falhou")
    token = r.json().get("token")
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    time.sleep(0.1)

    # 3) Criar usuário (perfil)
    print("3) Criando usuário de demonstração...")
    r = requests.post(f"{BASE}/usuarios", json={"nome": "Demo User", "email": f"user{ts}@example.com"}, headers=headers)
    show(r)
    user_id = r.json().get("id")
    time.sleep(0.1)

    # 4) Criar enquete
    print("4) Criando enquete...")
    r = requests.post(
        f"{BASE}/enquetes",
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
    print("5) Abrindo enquete (estado -> aberta)...")
    r = requests.patch(f"{BASE}/enquetes/{enquete_id}/estado", json={"estado": "aberta"}, headers=headers)
    show(r)
    time.sleep(0.1)

    # 6) Votar
    print("6) Registrando voto (opcao_id=1)...")
    r = requests.post(f"{BASE}/votos", json={"enquete_id": enquete_id, "opcao_id": 1, "usuario_id": user_id}, headers=headers)
    show(r)
    time.sleep(0.1)

    # 7) Resultado
    print("7) Buscando resultado da enquete...")
    r = requests.get(f"{BASE}/votos/resultado/{enquete_id}", headers=headers)
    show(r)

    print("Demo concluída.")
