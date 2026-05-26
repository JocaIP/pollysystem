# PlataformaVotacao — Roteiro de Apresentação

Este documento serve como roteiro completo (5–10 minutos) para a apresentação do projeto ao professor, com comandos práticos, pontos técnicos, e onde encontrar os trechos de código que ilustram os padrões de projeto utilizados.

## Resumo do projeto
- Aplicação de enquetes com backend (API Flask) e um cliente desktop em Qt (PySide6). Suporta criação de usuários, criação e mudança de estado de enquetes (rascunho / aberta / encerrada), registro de votos e exibição de resultados.
- Código principal: API em `server.py` e cliente desktop em `main.py` + `ui/windows/*`.

## Como executar rápido (ambiente de desenvolvimento)

1. Criar e ativar um virtualenv e instalar dependências:

PowerShell:
```powershell
cd "c:\Users\JOÃO VITOR\OneDrive\Área de Trabalho\pollysystem"
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Linux/macOS:
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

2. Rodar a aplicação desktop (demonstrar funcionalidade offline):
```powershell
python main.py
```

3. Rodar o servidor web (opcional)
```powershell
# $env:SHOW_UI = "1"
python server.py
```

4. Rodar testes automatizados:
```bash
python -m pytest -q
# Resultado esperado: 22 passed
```

## Entrega / artefatos
- Branch de entrega: `deliver/desktop` (local).
- ZIP pronto para entrega: `deliver-desktop.zip` (na raiz do projeto).
- Scripts de build com PyInstaller: `scripts/build_exe.ps1` e `scripts/build_exe.sh`.

## Arquitetura (resumo)
- Separação clara de camadas: Models → Repositories → Services → Controllers → UI (Desktop e Web).
- Arquivos relevantes:
  - Model / Estado e Opções: [app/models/enquete.py](app/models/enquete.py)
  - Serviços (Factory / criação): [app/services/enquete_service.py](app/services/enquete_service.py)
  - Votos e Observer: [app/services/voto_service.py](app/services/voto_service.py)
  - Repositórios (exemplo): [app/repositories/usuario_repository.py](app/repositories/usuario_repository.py)
  - Dependências / injeção simples: [app/dependencies.py](app/dependencies.py)
  - Controllers (adapters para UI): [controllers/auth_controller.py](controllers/auth_controller.py), [controllers/poll_controller.py](controllers/poll_controller.py), [controllers/vote_controller.py](controllers/vote_controller.py)
  - UI Desktop (principais janelas): [ui/windows/dashboard_window.py](ui/windows/dashboard_window.py), [ui/windows/create_poll_window.py](ui/windows/create_poll_window.py), [ui/windows/vote_window.py](ui/windows/vote_window.py), [ui/windows/polls_window.py](ui/windows/polls_window.py), [ui/windows/results_window.py](ui/windows/results_window.py)

## Design Patterns utilizados (onde procurar e como explicar)
- **State Pattern** — `app/models/enquete.py`: a `Enquete` contém um `_estado` que controla `pode_votar()` e transições (`transitar_para`). Explique como isso isola regras de transição entre `rascunho` → `aberta` → `encerrada`.
- **Factory** — `app/services/enquete_service.py::FabricaDeEnquetes`: centraliza a criação das enquetes e suas opções.
- **Observer** — `app/services/voto_service.py`: possui observadores que são notificados quando o resultado muda (boa oportunidade para falar de extensibilidade/notifications).
- **Repository** — `app/repositories/*`: abstrai armazenamento em memória (substituível por DB real).
- **Service Layer** — `app/services/*`: concentra regras de negócio (validações, contadores, transições).
- **Adapter/Controller** — `controllers/*`: adaptam chamadas da UI para os services existentes, preservando lógica.

Coloque cada padrão em 1-2 frases na apresentação e mostre o arquivo respectivo.

## Roteiro de apresentação (5–10 minutos)
Segue um roteiro por slides com tempo sugerido e texto do que dizer. Ajuste as falas ao estilo do apresentador.

**Slide 1 — Título & Equipe (20s)**
- Mostrar: título do projeto e nomes dos integrantes.
- Dizer: "Somos a equipe X. Nosso projeto é a PlataformaVotacao — um sistema para gerenciar enquetes, votos e resultados, com backend e cliente desktop." 

**Slide 2 — Problema e Objetivos (40s)**
- Mostrar: bullets com problema (coletar opiniões/decisões de forma simples) e objetivos (CRUD de enquetes, votação segura, UI desktop e testes).
- Dizer: explique o objetivo funcional, público e restrições (ex.: entrega em QTI + desktop).

**Slide 3 — Requisitos & Stack (30s)**
- Mostrar: lista curta de requisitos (registro, autenticação, criar enquetes, votar, ver resultados) e tecnologias: Python, Flask (API), PySide6 (desktop), pytest (testes).
- Dizer: mencionar compatibilidade e dependências (veja `requirements.txt`).

**Slide 4 — Arquitetura (60s)**
- Mostrar: diagrama simples (UI → Controller → Service → Repository → Model). Aponte para arquivos: [app/dependencies.py](app/dependencies.py), [controllers/](controllers/).
- Dizer: explique fluxo de uma ação (ex.: criar enquete pela UI → `PollController` → `GerenciamentoEnqueteService` → `EnqueteRepository`).

**Slide 5 — Padrões de Projeto (120s)**
- Mostrar: lista de padrões (State, Factory, Observer, Repository, Service, Adapter). Para cada padrão diga: 1) O que é em 1 frase, 2) Onde está no código (arquivo), 3) Por que usamos aqui.
  - Ex.: "State: `app/models/enquete.py` — cada estado encapsula regras de votar e transição; evita condicionais espalhadas."
  - Ex.: "Observer: `app/services/voto_service.py` — notifica observers quando resultados mudam; facilita extensões como webhooks/updates em tempo real."

**Slide 6 — Demo (90s)**
- Mostrar/Executar: abrir `main.py` (desktop), criar conta, criar enquete (selecionar estado “Aberta”), abrir `Todas as Enquetes`, abrir votação, votar e ver resultados (gráfico).
- Comandos rápidos para mostrar no terminal (opcional):
  - Rodar app desktop: `python main.py`  
  - Rodar servidor: `python server.py`  
  - Testes: `python -m pytest -q` (mostrar 22 passed)

**Slide 7 — Testes e Entregáveis (40s)**
- Mostrar: `tests/test_endpoints.py` e resultados do `pytest`.
- Dizer: onde encontrar o branch/zip (branch `deliver/desktop`, arquivo `deliver-desktop.zip`). Explique rapidamente como foi feito o empacotamento e scripts (`scripts/build_exe.*`).

**Slide 8 — Próximos passos / Perguntas (30s)**
- Mostrar: bullets com melhorias possíveis (persistência em DB, testes UI com `pytest-qt`, polimento visual, empacotamento instalador).
- Dizer: abrir para perguntas.

## Demo passo-a-passo (passo-a-passo para ser mostrado em ~90s)
1. Abrir o aplicativo: `python main.py`.
2. Criar uma conta via `Criar conta` (Register).
3. Abrir `Dashboard` → `Enquetes` → `Criar Enquete` (preencher título, 2+ opções, selecionar `Aberta` no campo Estado inicial) → Criar.
4. Em `Dashboard` → `Ver todas as enquetes` → selecionar a enquete criada → `Abrir Votação` → selecionar opção → `Votar`.
5. `Ver Resultados` → gráfico (se `matplotlib` estiver disponível) ou resumo textual.

## Onde mostrar o código durante a apresentação
- Mostre `app/models/enquete.py` quando explicar o State Pattern.  
- Mostre `app/services/enquete_service.py` para falar da factory e da criação.  
- Mostre `app/services/voto_service.py` para falar do Observer e das notificações.  
- Mostre `controllers/poll_controller.py` e `controllers/auth_controller.py` para explicar a adaptação UI → services.  
- Abra `ui/windows/*` (ex.: `dashboard_window.py`, `polls_window.py`, `vote_window.py`) quando fizer a demo da interface.

## Checklist pré-apresentação (5 minutos antes)
- Ativar venv e executar `python -m pytest -q` — confirmar `22 passed`.
- Executar `python main.py` e deixar a janela principal aberta.
- Ter o `deliver-desktop.zip` e o branch `deliver/desktop` prontos para compartilhamento.

## Notas finais
- Se quiser, eu posso gerar um arquivo de slides (.pptx) automaticamente com estes pontos e as notas do orador.
- Deseja que eu gere os slides agora, ou prefere apenas o roteiro em `README.md`?

***Fim do README — roteiro pronto para apresentação.***
