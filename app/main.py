from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.dependencies import autenticacao_service
from app.controllers.autenticacao_controller import router as auth_router
from app.controllers.usuario_controller import router as usuario_router
from app.controllers.enquete_controller import router as enquete_router
from app.controllers.voto_controller import router as voto_router

ROTAS_PUBLICAS = {
    "/",
    "/auth/registrar",
    "/auth/login",
    "/docs",
    "/redoc",
    "/openapi.json",
    "/docs/oauth2-redirect"
}


def create_app() -> FastAPI:
    app = FastAPI()

    app.include_router(auth_router)
    app.include_router(usuario_router)
    app.include_router(enquete_router)
    app.include_router(voto_router)

    # Serve static UI pages
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    @app.get("/ui/cadastro")
    async def ui_cadastro():
        return RedirectResponse(url="/static/pages/cadastro.html")

    @app.get("/ui/enquetes")
    async def ui_enquetes():
        return RedirectResponse(url="/static/pages/enquetes.html")

    @app.get("/ui/usuarios")
    async def ui_usuarios():
        return RedirectResponse(url="/static/pages/usuarios.html")

    @app.get("/ui/votos")
    async def ui_votos():
        return RedirectResponse(url="/static/pages/votos.html")

    @app.middleware("http")
    async def proxy_autenticacao(request: Request, call_next):
        path = request.url.path
        # allow any public route or subpath (e.g. /docs/, /docs/oauth2-redirect, /static/...)
        is_public = False
        if request.method == "OPTIONS":
            is_public = True
        else:
            for p in ROTAS_PUBLICAS:
                if path == p or path.startswith(p + "/"):
                    is_public = True
                    break
            if path.startswith("/static"):
                is_public = True

        if is_public:
            return await call_next(request)
        # auth debug disabled in production

        token = request.headers.get("Authorization", "").replace("Bearer ", "").strip()
        if not autenticacao_service.validar_token(token):
            return JSONResponse({"erro": "Token inválido ou ausente"}, status_code=401)
        return await call_next(request)
    @app.get("/")
    async def root():
        html = """
        <!doctype html>
        <html lang="pt-BR">
        <head>
            <meta charset="utf-8" />
            <meta name="viewport" content="width=device-width,initial-scale=1" />
            <title>PlataformaVotacao — Demo</title>
            <link rel="stylesheet" href="/static/css/style.css">
        </head>
        <body>
            <div class="card">
                <div class="header">
                  <div class="brand"><div class="logo">PV</div><div><h1>PlataformaVotacao — Demo visual</h1><div class="muted">Use os formulários abaixo para demonstrar a API</div></div></div>
                  <div class="nav"><a href="/docs">Swagger</a><a href="/ui/cadastro">Cadastro</a><a href="/ui/enquetes">Enquetes</a><a href="/ui/usuarios">Usuários</a></div>
                </div>

                <div>
                    <h3>Autenticação</h3>
                    <input id="email" placeholder="email@example.com" />
                    <input id="senha" type="password" placeholder="senha" />
                    <div class="row">
                        <div class="col"><button onclick="registrar()">Registrar</button></div>
                        <div class="col"><button onclick="login()">Login</button></div>
                                </div>
                                        <div style="display:flex;align-items:center;gap:10px;margin-top:8px">
                                            <div class="muted">Token: <code class="token-display">(nenhum)</code></div>
                                            <input id="global_token" placeholder="Token (opcional)" style="min-width:260px" />
                                            <button id="global_token_set">Set</button>
                                            <button id="global_token_clear">Clear</button>
                                        </div>
                </div>

                <div>
                    <h3>Usuários</h3>
                    <input id="nome_usuario" placeholder="Nome do usuário" />
                    <input id="email_usuario" placeholder="email do usuário" />
                    <button onclick="criarUsuario()">Criar usuário</button>
                </div>

                <div>
                    <h3>Enquetes</h3>
                    <input id="titulo" placeholder="Titulo" />
                    <input id="descricao" placeholder="Descricao" />
                    <input id="criador_id" placeholder="Criador ID (numero)" />
                    <input id="opcoes" placeholder="Opcoes (vírgula)" />
                    <div class="row">
                        <div class="col"><button onclick="criarEnquete()">Criar enquete</button></div>
                        <div class="col"><button onclick="listarEnquetes()">Listar enquetes</button></div>
                    </div>
                    <div class="row">
                        <div class="col"><input id="enquete_id_estado" placeholder="Enquete ID"/></div>
                        <div class="col"><input id="novo_estado" placeholder="novo estado (aberta/encerrada)"/></div>
                        <div class="col"><button onclick="mudarEstado()">Mudar estado</button></div>
                    </div>
                </div>

                <div>
                    <h3>Votos / Resultado</h3>
                    <div class="row">
                        <div class="col"><input id="v_enquete_id" placeholder="Enquete ID"/></div>
                        <div class="col"><input id="v_opcao_id" placeholder="Opcao ID"/></div>
                        <div class="col"><input id="v_usuario_id" placeholder="Usuario ID"/></div>
                        <div class="col"><button onclick="votar()">Votar</button></div>
                    </div>
                    <div class="row">
                        <div class="col"><input id="r_enquete_id" placeholder="Enquete ID para resultado"/></div>
                        <div class="col"><button onclick="resultado()">Ver resultado</button></div>
                    </div>
                </div>

                <h3>Console</h3>
                <pre id="console">Pronto.</pre>
            </div>

            <script src="/static/js/global.js"></script>
            <script>
                const base = location.origin
                function write(v){document.getElementById('console').textContent = v}

                async function registrar(){
                    const email = document.getElementById('email').value
                    const senha = document.getElementById('senha').value
                    const r = await fetch(base + '/auth/registrar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email,senha})})
                    write(await r.text())
                }
                async function login(){
                    const email = document.getElementById('email').value
                    const senha = document.getElementById('senha').value
                    const r = await fetch(base + '/auth/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email,senha})})
                    const j = await r.json()
                    write(JSON.stringify(j, null, 2))
                    if(j.token) window.pv.setToken(j.token)
                }
                async function criarUsuario(){
                    const nome = document.getElementById('nome_usuario').value
                    const email = document.getElementById('email_usuario').value
                    const r = await authFetch(base + '/usuarios',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome,email})})
                    write(await r.text())
                }
                async function criarEnquete(){
                    const titulo = document.getElementById('titulo').value
                    const descricao = document.getElementById('descricao').value
                    const criador_id = parseInt(document.getElementById('criador_id').value)
                    const opcoes = document.getElementById('opcoes').value.split(',').map(s=>s.trim()).filter(Boolean)
                    const r = await authFetch(base + '/enquetes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({titulo,descricao,criador_id,opcoes})})
                    write(await r.text())
                }
                async function listarEnquetes(){
                    const r = await authFetch(base + '/enquetes')
                    write(await r.text())
                }
                async function mudarEstado(){
                    const id = document.getElementById('enquete_id_estado').value
                    const estado = document.getElementById('novo_estado').value
                    const r = await authFetch(base + '/enquetes/' + id + '/estado',{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({estado})})
                    write(await r.text())
                }
                async function votar(){
                    const enquete_id = parseInt(document.getElementById('v_enquete_id').value)
                    const opcao_id = parseInt(document.getElementById('v_opcao_id').value)
                    const usuario_id = parseInt(document.getElementById('v_usuario_id').value)
                    const r = await authFetch(base + '/votos',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({enquete_id,opcao_id,usuario_id})})
                    write(await r.text())
                }
                async function resultado(){
                    const id = document.getElementById('r_enquete_id').value
                    const r = await authFetch(base + '/votos/resultado/' + id)
                    write(await r.text())
                }
            </script>
        </body>
        </html>
        """
        return HTMLResponse(content=html, status_code=200)

    return app


if __name__ == "__main__":
    app = create_app()
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)