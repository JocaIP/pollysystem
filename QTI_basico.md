# QTI Básico — PlataformaVotacao

## Resumo do projeto

PlataformaVotacao é uma aplicação Flask que demonstra uma API e uma interface estática para criar enquetes, cadastrar usuários, autenticar e registrar votos. O projeto inclui endpoints REST, páginas estáticas (HTML/CSS/JS) e scripts para rodar uma demo.

## Objetivo do QTI

Preparar um QTI (resumo técnico) simples e objetivo para apresentar ao professor com as informações essenciais: propósito, escopo, funcionalidades, arquitetura, endpoints usados na demo e instruções de execução.

## Escopo desta entrega

- Documento explicativo básico (este arquivo).
- Lista dos principais endpoints para a demonstração.
- Instruções rápidas para executar a aplicação localmente.

## Funcionalidades principais

- Registro e login de usuários (autenticação simples para demonstração).
- CRUD mínimo de usuários (criar e listar).
- Criar enquetes, listar enquetes e alterar estado (aberta/fechada).
- Registrar votos e obter resultado por enquete.
- Páginas estáticas para navegação (`/ui/*`) e documentação interna (`/docs`).

## Arquitetura (visão rápida)

- Backend: Flask (aplicação em `app/`), com blueprints para cada área (auth, usuarios, enquetes, votos).
- Frontend: páginas estáticas em `app/static/pages/` (HTML + CSS + JS) servidas pelo Flask.
- Execução: `server.py` inicia o Flask e procura uma porta livre (default 8000).

## Endpoints principais (para demonstrar)

- Autenticação:
  - `POST /auth/registrar` — criar credenciais (body: `email`, `senha`, opcional `nome`).
  - `POST /auth/login` — obter token (body: `email`, `senha`).

- Usuários:
  - `POST /usuarios` — criar usuário (body: `nome`, `email`, `senha` opcional).
  - `GET /usuarios` — listar usuários.

- Enquetes:
  - `POST /enquetes` — criar enquete (body: `titulo`, `descricao`, `criador_id`, `opcoes`).
  - `GET /enquetes` — listar enquetes.
  - `GET /enquetes/<id>` — buscar enquete por id.
  - `PATCH /enquetes/<id>/estado` — mudar estado (body: `estado`).

- Votos:
  - `POST /votos` — registrar voto (body: `enquete_id`, `opcao_id`, `usuario_id`).
  - `GET /votos/resultado/<enquete_id>` — obter resultado da enquete.

## Tecnologias

- Python 3.10+
- Flask
- Dependências listadas em `requirements.txt`.

## Como executar rapidamente (para a apresentação)

1. Abrir PowerShell na pasta do projeto.
2. Instalar dependências:

```powershell
python -m pip install -r requirements.txt
```

3. Iniciar o servidor (qualquer uma das opções):

```powershell
./run_server.bat
# ou
./run_server.ps1
# ou
python server.py
```

4. Abrir no navegador:

- Interface: `http://127.0.0.1:8000/` (ou porta mostrada no terminal)
- Documentação API: `http://127.0.0.1:8000/docs`

5. Para demo automática: `./run_demo.bat` (mostra sequência de chamadas).

6. Executar testes: `./run_tests.bat` ou `pytest -q`.

## Critérios mínimos para a apresentação (aceitação)

- Conseguir iniciar o servidor localmente.
- Abrir `/` e `/docs` para mostrar interface e endpoints.
- Criar um usuário e uma enquete, e registrar pelo menos um voto, mostrando o resultado.

## Observações e próximos passos sugeridos

- Se precisar, posso: 1) rodar os testes agora, 2) iniciar o servidor local e compartilhar instruções passo-a-passo ou 3) preparar slides ou um roteiro curto de apresentação com comandos e screenshots.

---

Arquivo gerado automaticamente: `QTI_basico.md` — ajuste se quiser incluir mais detalhes ou capturas de tela.
