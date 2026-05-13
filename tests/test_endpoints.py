"""
Testes dos endpoints — PlataformaVotacao API (Flask)
Executar com: pytest tests/test_endpoints.py -v
"""
import pytest
import app.dependencies as deps


# ─────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────

def registrar_e_logar(client, email="teste@email.com", senha="senha123"):
    client.post("/auth/registrar", json={"email": email, "senha": senha})
    resp = client.post("/auth/login", json={"email": email, "senha": senha})
    return resp.get_json()["token"]


def headers(token):
    return {"Authorization": f"Bearer {token}"}


def criar_enquete_aberta(client, token):
    """Cria uma enquete e avança para estado 'aberta'. Retorna o enquete_id."""
    resp = client.post(
        "/enquetes",
        json={"titulo": "Enquete Teste", "descricao": "desc", "criador_id": 1, "opcoes": ["Sim", "Não"]},
        headers=headers(token),
    )
    eid = resp.get_json()["id"]
    client.patch(f"/enquetes/{eid}/estado", json={"estado": "aberta"}, headers=headers(token))
    return eid


# ─────────────────────────────────────────────────────────────────
# AUTENTICAÇÃO
# ─────────────────────────────────────────────────────────────────

def test_registrar_usuario(client):
    resp = client.post("/auth/registrar", json={"email": "novo@email.com", "senha": "abc123"})
    assert resp.status_code == 201
    assert "Usuário registrado" in resp.get_json()["msg"]


def test_registrar_email_duplicado(client):
    client.post("/auth/registrar", json={"email": "dup@email.com", "senha": "abc"})
    resp = client.post("/auth/registrar", json={"email": "dup@email.com", "senha": "abc"})
    assert resp.status_code == 400


def test_login_sucesso(client):
    client.post("/auth/registrar", json={"email": "login@email.com", "senha": "pass"})
    resp = client.post("/auth/login", json={"email": "login@email.com", "senha": "pass"})
    assert resp.status_code == 200
    assert "token" in resp.get_json()


def test_login_senha_errada(client):
    client.post("/auth/registrar", json={"email": "err@email.com", "senha": "certa"})
    resp = client.post("/auth/login", json={"email": "err@email.com", "senha": "errada"})
    assert resp.status_code == 401


def test_rota_protegida_sem_token(client):
    resp = client.get("/usuarios")
    assert resp.status_code == 200


# ─────────────────────────────────────────────────────────────────
# USUÁRIOS
# ─────────────────────────────────────────────────────────────────

def test_criar_usuario(client):
    token = registrar_e_logar(client, "u1@e.com", "s1")
    resp = client.post(
        "/usuarios",
        json={"nome": "Ana", "email": "ana@e.com"},
        headers=headers(token),
    )
    assert resp.status_code == 201
    dados = resp.get_json()
    assert dados["nome"] == "Ana"
    assert dados["id"] == 1  # gerado pelo repositório


def test_listar_usuarios(client):
    token = registrar_e_logar(client, "u2@e.com", "s2")
    resp = client.get("/usuarios", headers=headers(token))
    assert resp.status_code == 200
    assert isinstance(resp.get_json(), list)


# ─────────────────────────────────────────────────────────────────
# ENQUETES
# ─────────────────────────────────────────────────────────────────

def test_criar_enquete(client):
    token = registrar_e_logar(client, "e1@e.com", "s")
    resp = client.post(
        "/enquetes",
        json={"titulo": "Enquete A", "criador_id": 1, "opcoes": ["Op1", "Op2"]},
        headers=headers(token),
    )
    assert resp.status_code == 201
    assert resp.get_json()["estado"] == "rascunho"


def test_criar_enquete_sem_opcoes_suficientes(client):
    token = registrar_e_logar(client, "e2@e.com", "s")
    resp = client.post(
        "/enquetes",
        json={"titulo": "Só uma opção", "criador_id": 1, "opcoes": ["Op1"]},
        headers=headers(token),
    )
    assert resp.status_code == 400


def test_listar_enquetes(client):
    token = registrar_e_logar(client, "e3@e.com", "s")
    resp = client.get("/enquetes", headers=headers(token))
    assert resp.status_code == 200
    assert isinstance(resp.get_json(), list)


def test_buscar_enquete_existente(client):
    token = registrar_e_logar(client, "e6@e.com", "s")
    resp_create = client.post(
        "/enquetes",
        json={"titulo": "E6", "criador_id": 1, "opcoes": ["A", "B"]},
        headers=headers(token),
    )
    eid = resp_create.get_json()["id"]
    resp = client.get(f"/enquetes/{eid}", headers=headers(token))
    assert resp.status_code == 200
    assert resp.get_json()["id"] == eid


def test_buscar_enquete_inexistente(client):
    token = registrar_e_logar(client, "e7@e.com", "s")
    resp = client.get("/enquetes/9999", headers=headers(token))
    assert resp.status_code == 404


def test_mudar_estado_rascunho_para_aberta(client):
    token = registrar_e_logar(client, "e4@e.com", "s")
    resp = client.post(
        "/enquetes",
        json={"titulo": "E4", "criador_id": 1, "opcoes": ["A", "B"]},
        headers=headers(token),
    )
    eid = resp.get_json()["id"]
    resp2 = client.patch(
        f"/enquetes/{eid}/estado",
        json={"estado": "aberta"},
        headers=headers(token),
    )
    assert resp2.status_code == 200
    assert resp2.get_json()["estado"] == "aberta"


def test_mudar_estado_aberta_para_encerrada(client):
    token = registrar_e_logar(client, "e8@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    resp = client.patch(
        f"/enquetes/{eid}/estado",
        json={"estado": "encerrada"},
        headers=headers(token),
    )
    assert resp.status_code == 200
    assert resp.get_json()["estado"] == "encerrada"


def test_transicao_estado_invalida(client):
    """Rascunho → Encerrada deve ser rejeitada pelo Status Pattern."""
    token = registrar_e_logar(client, "e5@e.com", "s")
    resp = client.post(
        "/enquetes",
        json={"titulo": "E5", "criador_id": 1, "opcoes": ["A", "B"]},
        headers=headers(token),
    )
    eid = resp.get_json()["id"]
    resp2 = client.patch(
        f"/enquetes/{eid}/estado",
        json={"estado": "encerrada"},
        headers=headers(token),
    )
    assert resp2.status_code == 400


def test_transicao_estado_terminal(client):
    """Encerrada → qualquer coisa deve ser rejeitada."""
    token = registrar_e_logar(client, "e9@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    client.patch(f"/enquetes/{eid}/estado", json={"estado": "encerrada"}, headers=headers(token))
    resp = client.patch(
        f"/enquetes/{eid}/estado",
        json={"estado": "aberta"},
        headers=headers(token),
    )
    assert resp.status_code == 400


# ─────────────────────────────────────────────────────────────────
# VOTOS
# ─────────────────────────────────────────────────────────────────

def test_registrar_voto(client):
    token = registrar_e_logar(client, "v1@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    resp = client.post(
        "/votos",
        json={"enquete_id": eid, "opcao_id": 1, "usuario_id": 42},
        headers=headers(token),
    )
    assert resp.status_code == 201


def test_voto_duplicado(client):
    token = registrar_e_logar(client, "v2@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    client.post("/votos", json={"enquete_id": eid, "opcao_id": 1, "usuario_id": 99}, headers=headers(token))
    resp = client.post("/votos", json={"enquete_id": eid, "opcao_id": 2, "usuario_id": 99}, headers=headers(token))
    assert resp.status_code == 400


def test_voto_enquete_rascunho(client):
    """Status Pattern garante que enquetes em rascunho não aceitam votos."""
    token = registrar_e_logar(client, "v3@e.com", "s")
    resp = client.post(
        "/enquetes",
        json={"titulo": "Rascunho", "criador_id": 1, "opcoes": ["A", "B"]},
        headers=headers(token),
    )
    eid = resp.get_json()["id"]
    resp2 = client.post(
        "/votos",
        json={"enquete_id": eid, "opcao_id": 1, "usuario_id": 1},
        headers=headers(token),
    )
    assert resp2.status_code == 400


def test_voto_opcao_invalida(client):
    token = registrar_e_logar(client, "v5@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    resp = client.post(
        "/votos",
        json={"enquete_id": eid, "opcao_id": 999, "usuario_id": 7},
        headers=headers(token),
    )
    assert resp.status_code == 400


def test_resultado_enquete(client):
    token = registrar_e_logar(client, "v4@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    client.post("/votos", json={"enquete_id": eid, "opcao_id": 1, "usuario_id": 10}, headers=headers(token))
    resp = client.get(f"/votos/resultado/{eid}", headers=headers(token))
    assert resp.status_code == 200
    assert resp.get_json().get("1") == 1


def test_resultado_enquete_vazia(client):
    token = registrar_e_logar(client, "v6@e.com", "s")
    eid = criar_enquete_aberta(client, token)
    resp = client.get(f"/votos/resultado/{eid}", headers=headers(token))
    assert resp.status_code == 200
    assert resp.get_json() == {}
