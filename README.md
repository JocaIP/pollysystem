# PlataformaVotacao — Entrega final (QTI + Frontend)

Este repositório contém uma API Flask simples para gerenciar enquetes, votos e usuários, além de um frontend estático mínimo para demonstração.

Resumo rápido
- A raiz (`/`) exibe o QTI por padrão.
- Para abrir o frontend web (UI) use a variável de ambiente `SHOW_UI=1`. Quando habilitado, `GET /` redireciona para `/ui/enquetes`.

Pré-requisitos
- Python 3.10+

Instalação de dependências
```powershell
python -m pip install -r requirements.txt
```

Iniciar o servidor localmente

PowerShell:
```powershell
$env:SHOW_UI = "1"  # habilita a UI estática
python server.py
```

CMD:
```cmd
set SHOW_UI=1
python server.py
```

Linux/macOS:
```bash
SHOW_UI=1 python server.py
```

URLs úteis
- QTI (resumo técnico): `http://localhost:8000/` (quando `SHOW_UI` NÃO estiver definido)
- Frontend UI: `http://localhost:8000/ui/enquetes` (quando `SHOW_UI=1`)
- Documentação da API: `http://localhost:8000/docs`

Testes
```bash
python -m pytest -q
```
Resultado esperado: `22 passed`.

Como usar rapidamente (exemplos curl)
- Registrar usuário:
	```bash
	curl -X POST http://localhost:8000/auth/registrar -H "Content-Type: application/json" -d '{"email":"u1@example.com","senha":"s1"}'
	```
- Login (retorna token):
	```bash
	curl -X POST http://localhost:8000/auth/login -H "Content-Type: application/json" -d '{"email":"u1@example.com","senha":"s1"}'
	```
- Criar enquete:
	```bash
	curl -X POST http://localhost:8000/enquetes -H "Content-Type: application/json" -H "Authorization: Bearer <token>" -d '{"titulo":"Enq Teste","criador_id":1,"opcoes":["Sim","Nao"]}'
	```
- Abrir enquete (mudar estado para `aberta`):
	```bash
	curl -X PATCH http://localhost:8000/enquetes/1/estado -H "Content-Type: application/json" -H "Authorization: Bearer <token>" -d '{"estado":"aberta"}'
	```
- Votar:
	```bash
	curl -X POST http://localhost:8000/votos -H "Content-Type: application/json" -H "Authorization: Bearer <token>" -d '{"enquete_id":1,"opcao_id":1,"usuario_id":42}'
	```
- Ver resultado:
	```bash
	curl http://localhost:8000/votos/resultado/1 -H "Authorization: Bearer <token>"
	```

O que foi alterado/entregue
- Adicionado campo/select de estado no frontend em `app/static/pages/enquetes.html`.
- Quando `SHOW_UI=1`, a raiz redireciona automaticamente para a UI (`/ui/enquetes`).
- Removidos scripts e cliente Qt não essenciais para simplificar a entrega.

Se quiser que eu faça commit e crie um branch/PR com essas mudanças, eu posso (me diga o nome do branch).