from flask import Flask, request, jsonify, redirect, send_from_directory
from app.dependencies import autenticacao_service
from app.controllers.autenticacao_controller import auth_bp
from app.controllers.usuario_controller import usuario_bp
from app.controllers.enquete_controller import enquete_bp
from app.controllers.voto_controller import voto_bp

ROTAS_PUBLICAS = {
    "/",
    "/auth/registrar",
    "/auth/login",
    "/docs",
    "/favicon.ico"
}

PREFIXES_PUBLICAS = {
    "/static",
    "/ui"
}


def create_app() -> Flask:
    app = Flask(__name__)

    app.register_blueprint(auth_bp)
    app.register_blueprint(usuario_bp)
    app.register_blueprint(enquete_bp)
    app.register_blueprint(voto_bp)

    # Serve static UI pages
    @app.route('/static/<path:filename>')
    def static_files(filename):
        return send_from_directory('app/static', filename)

    @app.route("/ui/cadastro")
    def ui_cadastro():
        return redirect("/static/pages/cadastro.html")

    @app.route("/ui/enquetes")
    def ui_enquetes():
        return redirect("/static/pages/enquetes.html")

    @app.route("/ui/usuarios")
    def ui_usuarios():
        return redirect("/static/pages/usuarios.html")

    @app.route("/ui/votos")
    def ui_votos():
        return redirect("/static/pages/votos.html")
    
        @app.route("/docs")
        def docs_page():
            html = """
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <meta charset="utf-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Documentação da API - PlataformaVotacao</title>
                <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
                <style>
                    body { font-family: 'Inter', sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 32px; }
                    a { color: #38bdf8; text-decoration: none; }
                    a:hover { text-decoration: underline; }
                    .container { max-width: 1000px; margin: auto; }
                    h1, h2 { margin-bottom: 14px; }
                    p { margin-bottom: 18px; line-height: 1.6; }
                    pre { background: #020617; padding: 16px; border-radius: 12px; overflow-x: auto; }
                    .endpoint { margin-bottom: 24px; }
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>Documentação da API</h1>
                    <p>Bem-vindo à documentação interna da PlataformaVotacao. Use os endpoints abaixo para testar a API diretamente ou com o frontend.</p>

                    <div class="endpoint">
                        <h2>Autenticação</h2>
                        <pre>POST /auth/registrar
    {
      "email": "usuario@example.com",
      "senha": "senha123"
    }</pre>
                        <pre>POST /auth/login
    {
      "email": "usuario@example.com",
      "senha": "senha123"
    }</pre>
                    </div>

                    <div class="endpoint">
                        <h2>Usuários</h2>
                        <pre>GET /usuarios</pre>
                        <pre>POST /usuarios
    {
      "nome": "Nome",
      "email": "email@example.com",
      "senha": "senha123"
    }</pre>
                    </div>

                    <div class="endpoint">
                        <h2>Enquetes</h2>
                        <pre>GET /enquetes</pre>
                        <pre>GET /enquetes/&lt;id&gt;</pre>
                        <pre>POST /enquetes
    {
      "titulo": "Minha enquete",
      "descricao": "Descrição",
      "criador_id": 1,
      "opcoes": ["Sim", "Não"]
    }</pre>
                        <pre>PATCH /enquetes/&lt;id&gt;/estado
    {
      "estado": "aberta"
    }</pre>
                    </div>

                    <div class="endpoint">
                        <h2>Votos</h2>
                        <pre>POST /votos
    {
      "enquete_id": 1,
      "usuario_id": 1,
      "opcao": "Sim"
    }</pre>
                        <pre>GET /votos/resultado/&lt;enquete_id&gt;</pre>
                    </div>

                    <p>Você também pode navegar pelas páginas do frontend:</p>
                    <ul>
                        <li><a href="/">Página inicial</a></li>
                        <li><a href="/ui/cadastro">Cadastro</a></li>
                        <li><a href="/ui/enquetes">Enquetes</a></li>
                        <li><a href="/ui/usuarios">Usuários</a></li>
                    </ul>
                </div>
            </body>
            </html>
            """
            return html, 200, {'Content-Type': 'text/html'}

    @app.before_request
    def proxy_autenticacao():
        path = request.path
        # allow any public route or subpath (e.g. /static/..., /ui/...)
        is_public = False
        if request.method == "OPTIONS":
            is_public = True
        else:
            for p in ROTAS_PUBLICAS:
                if path == p:
                    is_public = True
                    break
            for p in PREFIXES_PUBLICAS:
                if path.startswith(p):
                    is_public = True
                    break

        if is_public:
            return
        # auth disabled for demo
        # token = request.headers.get("Authorization", "").replace("Bearer ", "").strip()
        # if not autenticacao_service.validar_token(token):
        #     return jsonify({"erro": "Token inválido ou ausente"}), 401
    @app.route("/")
    def root():
        html = """
    <!doctype html>
    <html lang="pt-BR">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width,initial-scale=1" />

        <title>PlataformaVotacao</title>

        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

        <style>
            *{
                margin:0;
                padding:0;
                box-sizing:border-box;
            }

            body{
                font-family:'Inter',sans-serif;
                background: linear-gradient(135deg,#0f172a,#1e293b);
                color:white;
                min-height:100vh;
                padding:40px;
            }

            .container{
                max-width:1200px;
                margin:auto;
            }

            .topbar{
                display:flex;
                justify-content:space-between;
                align-items:center;
                margin-bottom:40px;
                flex-wrap:wrap;
                gap:20px;
            }

            .logo{
                display:flex;
                align-items:center;
                gap:15px;
            }

            .logo-icon{
                width:60px;
                height:60px;
                border-radius:18px;
                background:linear-gradient(135deg,#3b82f6,#06b6d4);
                display:flex;
                align-items:center;
                justify-content:center;
                font-weight:700;
                font-size:22px;
            }

            .title h1{
                font-size:32px;
                font-weight:700;
            }

            .title p{
                color:#94a3b8;
                margin-top:5px;
            }

            .nav{
                display:flex;
                gap:15px;
                flex-wrap:wrap;
            }

            .nav a{
                text-decoration:none;
                color:white;
                padding:10px 18px;
                background:rgba(255,255,255,0.08);
                border:1px solid rgba(255,255,255,0.1);
                border-radius:12px;
                transition:0.3s;
            }

            .nav a:hover{
                background:#3b82f6;
                transform:translateY(-2px);
            }

            .grid{
                display:grid;
                grid-template-columns:repeat(auto-fit,minmax(350px,1fr));
                gap:25px;
            }

            .card{
                background:rgba(255,255,255,0.06);
                backdrop-filter:blur(10px);
                border:1px solid rgba(255,255,255,0.08);
                border-radius:22px;
                padding:25px;
                box-shadow:0 10px 30px rgba(0,0,0,0.3);
            }

            .card h2{
                margin-bottom:20px;
                font-size:22px;
                color:#f8fafc;
            }

            .input-group{
                display:flex;
                flex-direction:column;
                gap:14px;
            }

            input{
                width:100%;
                padding:14px;
                border:none;
                border-radius:12px;
                background:#0f172a;
                color:white;
                font-size:15px;
                outline:none;
                border:1px solid transparent;
                transition:0.3s;
            }

            input:focus{
                border:1px solid #3b82f6;
            }

            button{
                padding:14px;
                border:none;
                border-radius:12px;
                background:linear-gradient(135deg,#2563eb,#06b6d4);
                color:white;
                font-weight:600;
                cursor:pointer;
                transition:0.3s;
            }

            button:hover{
                transform:translateY(-2px);
                opacity:0.95;
            }

            .row{
                display:flex;
                gap:10px;
                flex-wrap:wrap;
            }

            .row button{
                flex:1;
            }

            .console{
                margin-top:35px;
                background:#020617;
                border-radius:18px;
                padding:25px;
                border:1px solid rgba(255,255,255,0.08);
            }

            .console h2{
                margin-bottom:15px;
            }

            pre{
                white-space:pre-wrap;
                color:#38bdf8;
                font-size:14px;
            }

            .token-box{
                margin-top:15px;
                padding:14px;
                border-radius:12px;
                background:#0f172a;
                color:#94a3b8;
                font-size:14px;
            }

            @media(max-width:768px){
                body{
                    padding:20px;
                }

                .topbar{
                    flex-direction:column;
                    align-items:flex-start;
                }

                .title h1{
                    font-size:24px;
                }
            }
        </style>
    </head>

    <body>

        <div class="container">

            <div class="topbar">

                <div class="logo">
                    <div class="logo-icon">PV</div>

                    <div class="title">
                        <h1>PlataformaVotacao</h1>
                        <p>Sistema de enquetes online — Demonstração API Flask</p>
                    </div>
                </div>

                <div class="nav">
                    <a href="/docs">Documentação</a>
                    <a href="/ui/cadastro">Cadastro</a>
                    <a href="/ui/enquetes">Enquetes</a>
                    <a href="/ui/usuarios">Usuários</a>
                </div>

            </div>

            <div class="grid">

                <!-- AUTH -->
                <div class="card">
                    <h2>Autenticação</h2>

                    <div class="input-group">
                        <input id="email" placeholder="Email">
                        <input id="senha" type="password" placeholder="Senha">

                        <div class="row">
                            <button onclick="registrar()">Registrar</button>
                            <button onclick="login()">Login</button>
                        </div>

                        <div class="token-box">
                            Token atual:
                            <code class="token-display">(nenhum)</code>
                        </div>
                    </div>
                </div>

                <!-- USUARIO -->
                <div class="card">
                    <h2>Usuários</h2>

                    <div class="input-group">
                        <input id="nome_usuario" placeholder="Nome do usuário">
                        <input id="email_usuario" placeholder="Email do usuário">

                        <button onclick="criarUsuario()">
                            Criar Usuário
                        </button>
                    </div>
                </div>

                <!-- ENQUETES -->
                <div class="card">
                    <h2>Enquetes</h2>

                    <div class="input-group">

                        <input id="titulo" placeholder="Título">
                        <input id="descricao" placeholder="Descrição">
                        <input id="criador_id" placeholder="Criador ID">
                        <input id="opcoes" placeholder="Opções separadas por vírgula">

                        <div class="row">
                            <button onclick="criarEnquete()">
                                Criar
                            </button>

                            <button onclick="listarEnquetes()">
                                Listar
                            </button>
                        </div>

                        <input id="enquete_id_estado" placeholder="ID da enquete">
                        <input id="novo_estado" placeholder="aberta ou encerrada">

                        <button onclick="mudarEstado()">
                            Alterar Estado
                        </button>

                    </div>
                </div>

                <!-- VOTOS -->
                <div class="card">
                    <h2>Votação</h2>

                    <div class="input-group">

                        <input id="v_enquete_id" placeholder="Enquete ID">
                        <input id="v_opcao_id" placeholder="Opção ID">
                        <input id="v_usuario_id" placeholder="Usuário ID">

                        <button onclick="votar()">
                            Registrar Voto
                        </button>

                        <input id="r_enquete_id" placeholder="Enquete ID resultado">

                        <button onclick="resultado()">
                            Ver Resultado
                        </button>

                    </div>
                </div>

            </div>

            <div class="console">
                <h2>Console da API</h2>
                <pre id="console">Sistema iniciado...</pre>
            </div>

        </div>

        <script src="/static/js/global.js"></script>

        <script>

            const base = location.origin

            function write(v){
                document.getElementById('console').textContent = v
            }

            async function registrar(){
                const email = document.getElementById('email').value
                const senha = document.getElementById('senha').value

                const r = await fetch(base + '/auth/registrar',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({email,senha})
                })

                write(await r.text())
            }

            async function login(){

                const email = document.getElementById('email').value
                const senha = document.getElementById('senha').value

                const r = await fetch(base + '/auth/login',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({email,senha})
                })

                const j = await r.json()

                write(JSON.stringify(j,null,2))

                if(j.token){
                    window.pv.setToken(j.token)
                }
            }

            async function criarUsuario(){

                const nome = document.getElementById('nome_usuario').value
                const email = document.getElementById('email_usuario').value

                const r = await authFetch(base + '/usuarios',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({nome,email})
                })

                write(await r.text())
            }

            async function criarEnquete(){

                const titulo = document.getElementById('titulo').value
                const descricao = document.getElementById('descricao').value
                const criador_id = parseInt(document.getElementById('criador_id').value)

                const opcoes = document.getElementById('opcoes')
                    .value
                    .split(',')
                    .map(s => s.trim())
                    .filter(Boolean)

                const r = await authFetch(base + '/enquetes',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({
                        titulo,
                        descricao,
                        criador_id,
                        opcoes
                    })
                })

                write(await r.text())
            }

            async function listarEnquetes(){

                const r = await authFetch(base + '/enquetes')

                write(await r.text())
            }

            async function mudarEstado(){

                const id = document.getElementById('enquete_id_estado').value
                const estado = document.getElementById('novo_estado').value

                const r = await authFetch(base + '/enquetes/' + id + '/estado',{
                    method:'PATCH',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({estado})
                })

                write(await r.text())
            }

            async function votar(){

                const enquete_id = parseInt(document.getElementById('v_enquete_id').value)
                const opcao_id = parseInt(document.getElementById('v_opcao_id').value)
                const usuario_id = parseInt(document.getElementById('v_usuario_id').value)

                const r = await authFetch(base + '/votos',{
                    method:'POST',
                    headers:{'Content-Type':'application/json'},
                    body:JSON.stringify({
                        enquete_id,
                        opcao_id,
                        usuario_id
                    })
                })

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
        return html, 200, {'Content-Type': 'text/html'}

    @app.route("/polls")
    def polls():
        html = """
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Enquetes - PlataformaVotacao</title>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body { font-family: 'Inter', sans-serif; background: #f5f5f5; color: #333; }
                .header { background: #667eea; color: white; padding: 20px; text-align: center; }
                .header h1 { margin-bottom: 10px; }
                .nav { margin-top: 20px; }
                .nav a { color: white; text-decoration: none; margin: 0 15px; padding: 10px; border-radius: 5px; background: rgba(255,255,255,0.2); }
                .nav a:hover { background: rgba(255,255,255,0.3); }
                .container { max-width: 1200px; margin: 20px auto; padding: 20px; }
                .poll { background: white; margin: 20px 0; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                .poll h3 { margin-bottom: 10px; }
                .poll p { margin-bottom: 10px; color: #666; }
                .options { margin: 10px 0; }
                .option { margin: 5px 0; }
                .btn { padding: 10px 20px; background: #667eea; color: white; border: none; border-radius: 5px; cursor: pointer; }
                .btn:hover { background: #5a67d8; }
                .login-msg { color: red; }
            </style>
        </head>
        <body>
            <header class="header">
                <h1>Enquetes Disponíveis</h1>
                <nav class="nav">
                    <a href="/">Home</a>
                    <a href="/login">Login</a>
                    <a href="/register">Cadastrar</a>
                </nav>
            </header>
            <div class="container" id="polls-container">
                <p>Carregando enquetes...</p>
            </div>
            <script>
                const base = location.origin;
                const token = localStorage.getItem('pv_token') || '';
                const pollsContainer = document.getElementById('polls-container');

                async function loadPolls() {
                    try {
                        const headers = token ? { 'Authorization': 'Bearer ' + token } : {};
                        const response = await fetch(base + '/enquetes', { headers });
                        const polls = await response.json();
                        displayPolls(polls);
                    } catch (error) {
                        pollsContainer.innerHTML = '<p>Erro ao carregar enquetes.</p>';
                    }
                }

                function displayPolls(polls) {
                    if (!Array.isArray(polls) || polls.length === 0) {
                        pollsContainer.innerHTML = '<p>Nenhuma enquete disponível.</p>';
                        return;
                    }
                    pollsContainer.innerHTML = polls.map(poll => `
                        <div class="poll">
                            <h3>${poll.titulo}</h3>
                            <p>${poll.descricao || 'Sem descrição'}</p>
                            <p>Estado: ${poll.estado}</p>
                            <div class="options">
                                ${poll.opcoes.map((op, index) => `
                                    <div class="option">
                                        <input type="radio" name="poll-${poll.id}" value="${index}" id="opt-${poll.id}-${index}">
                                        <label for="opt-${poll.id}-${index}">${op.texto}</label>
                                    </div>
                                `).join('')}
                            </div>
                            ${token ? `<button class="btn" onclick="vote(${poll.id})">Votar</button>` : '<p class="login-msg">Faça login para votar.</p>'}
                            <button class="btn" onclick="viewResults(${poll.id})">Ver Resultados</button>
                        </div>
                    `).join('');
                }

                async function vote(pollId) {
                    const selected = document.querySelector(`input[name="poll-${pollId}"]:checked`);
                    if (!selected) {
                        alert('Selecione uma opção.');
                        return;
                    }
                    const opcaoId = parseInt(selected.value);
                    // Assume user id is 1 for demo
                    const usuarioId = 1;
                    try {
                        const response = await fetch(base + '/votos', {
                            method: 'POST',
                            headers: {
                                'Content-Type': 'application/json',
                                'Authorization': 'Bearer ' + token
                            },
                            body: JSON.stringify({ enquete_id: pollId, opcao_id: opcaoId, usuario_id: usuarioId })
                        });
                        const result = await response.text();
                        alert('Voto registrado: ' + result);
                    } catch (error) {
                        alert('Erro ao votar.');
                    }
                }

                async function viewResults(pollId) {
                    try {
                        const headers = token ? { 'Authorization': 'Bearer ' + token } : {};
                        const response = await fetch(base + '/votos/resultado/' + pollId, { headers });
                        const results = await response.json();
                        alert('Resultados: ' + JSON.stringify(results, null, 2));
                    } catch (error) {
                        alert('Erro ao carregar resultados.');
                    }
                }

                loadPolls();
            </script>
        </body>
        </html>
        """
        return html, 200, {'Content-Type': 'text/html'}

    @app.route("/login")
    def login_page():
        html = """
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Login - PlataformaVotacao</title>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body { font-family: 'Inter', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                .container { background: rgba(255, 255, 255, 0.1); padding: 40px; border-radius: 10px; backdrop-filter: blur(10px); max-width: 400px; width: 100%; }
                h1 { text-align: center; margin-bottom: 30px; }
                .form-group { margin-bottom: 20px; }
                label { display: block; margin-bottom: 5px; }
                input { width: 100%; padding: 10px; border: none; border-radius: 5px; }
                .btn { width: 100%; padding: 10px; background: white; color: #667eea; border: none; border-radius: 5px; cursor: pointer; margin-top: 10px; }
                .btn:hover { background: #f0f0f0; }
                .link { text-align: center; margin-top: 20px; }
                .link a { color: white; text-decoration: none; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Fazer Login</h1>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" required>
                </div>
                <div class="form-group">
                    <label for="senha">Senha</label>
                    <input type="password" id="senha" required>
                </div>
                <button class="btn" onclick="login()">Entrar</button>
                <div class="link">
                    <a href="/register">Não tem conta? Cadastre-se</a>
                </div>
            </div>
            <script>
                const base = location.origin;
                async function login() {
                    const email = document.getElementById('email').value;
                    const senha = document.getElementById('senha').value;
                    try {
                        const response = await fetch(base + '/auth/login', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ email, senha })
                        });
                        const data = await response.json();
                        if (data.token) {
                            localStorage.setItem('pv_token', data.token);
                            alert('Login realizado!');
                            window.location.href = '/polls';
                        } else {
                            alert('Erro no login: ' + JSON.stringify(data));
                        }
                    } catch (error) {
                        alert('Erro ao fazer login.');
                    }
                }
            </script>
        </body>
        </html>
        """
        return html, 200, {'Content-Type': 'text/html'}

    @app.route("/register")
    def register_page():
        html = """
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Cadastro - PlataformaVotacao</title>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body { font-family: 'Inter', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; min-height: 100vh; display: flex; align-items: center; justify-content: center; }
                .container { background: rgba(255, 255, 255, 0.1); padding: 40px; border-radius: 10px; backdrop-filter: blur(10px); max-width: 400px; width: 100%; }
                h1 { text-align: center; margin-bottom: 30px; }
                .form-group { margin-bottom: 20px; }
                label { display: block; margin-bottom: 5px; }
                input { width: 100%; padding: 10px; border: none; border-radius: 5px; }
                .btn { width: 100%; padding: 10px; background: white; color: #667eea; border: none; border-radius: 5px; cursor: pointer; margin-top: 10px; }
                .btn:hover { background: #f0f0f0; }
                .link { text-align: center; margin-top: 20px; }
                .link a { color: white; text-decoration: none; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Cadastrar-se</h1>
                <div class="form-group">
                    <label for="nome">Nome</label>
                    <input type="text" id="nome" required>
                </div>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" required>
                </div>
                <div class="form-group">
                    <label for="senha">Senha</label>
                    <input type="password" id="senha" required>
                </div>
                <button class="btn" onclick="register()">Cadastrar</button>
                <div class="link">
                    <a href="/login">Já tem conta? Faça login</a>
                </div>
            </div>
            <script>
                const base = location.origin;
                async function register() {
                    const nome = document.getElementById('nome').value;
                    const email = document.getElementById('email').value;
                    const senha = document.getElementById('senha').value;
                    try {
                        const response = await fetch(base + '/usuarios', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ nome, email, senha })
                        });
                        const data = await response.json();
                        if (response.ok) {
                            alert('Cadastro realizado! Faça login.');
                            window.location.href = '/login';
                        } else {
                            alert('Erro no cadastro: ' + JSON.stringify(data));
                        }
                    } catch (error) {
                        alert('Erro ao cadastrar.');
                    }
                }
            </script>
        </body>
        </html>
        """
        return html, 200, {'Content-Type': 'text/html'}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)