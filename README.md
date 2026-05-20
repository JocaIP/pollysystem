# PlataformaVotacao — Instruções de execução (rápido)

Pré-requisitos:
- Python 3.10+ instalado
- No Windows: abra PowerShell ou Prompt de Comando na pasta do projeto

Instalação de dependências:

```powershell
python -m pip install -r requirements.txt
```

Rodando o servidor (Windows):

```powershell
# Usando o script
./run_server.bat
# Ou em PowerShell
./run_server.ps1
# Ou diretamente
python server.py
```

Acesse no navegador:
- Página visual da demo: `http://127.0.0.1:8000/`
- Documentação da API: `http://127.0.0.1:8000/docs`

Demo automática (não interativa):

```powershell
./run_demo.bat
```

Frontend Qt (recomendado para apresentação):

```powershell
./run_qt_frontend.bat
```

Observação: agora basta executar `./run_qt_frontend.bat` — ele inicia o servidor automaticamente no `localhost:8000` e abre o frontend Qt.

Executar testes:

```powershell
./run_tests.bat
# ou
pytest -q
```

Sugestão para apresentação:
- Abra o `README.md` e siga os passos: 1) instalar deps 2) iniciar servidor 3) abrir `/` 4) abrir `/docs` para ver a documentação 5) rodar `run_demo.bat` para mostrar sequência automática.

Se quiser, posso: 1) executar os testes agora e garantir que passaram, 2) iniciar o servidor para você verificar a UI localmente, ou 3) gerar um `requirements-lock.txt` com versões fixas.


enquete ser procurada por nome e não por id  ou criar um alias