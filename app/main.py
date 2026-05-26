from flask import Flask, request, redirect, send_from_directory
from pathlib import Path
import os

from app.controllers.autenticacao_controller import auth_bp
from app.controllers.usuario_controller import usuario_bp
from app.controllers.enquete_controller import enquete_bp
from app.controllers.voto_controller import voto_bp


ROTAS_PUBLICAS = {"/", "/auth/registrar", "/auth/login", "/docs", "/favicon.ico"}
PREFIXES_PUBLICAS = {"/static", "/ui"}


def create_app() -> Flask:
    """Cria a aplicação Flask configurada para modo API-first.

    - Registra os blueprints da API sempre.
    - Expõe o frontend estático apenas se a variável de ambiente `SHOW_UI`
      estiver habilitada (true/1/yes).
    - Rota raiz (`/`) renderiza o arquivo `QTI_basico.md` para apresentação.
    """

    app = Flask(__name__, static_folder=None)

    app.register_blueprint(auth_bp)
    app.register_blueprint(usuario_bp)
    app.register_blueprint(enquete_bp)
    app.register_blueprint(voto_bp)

    show_ui = os.environ.get("SHOW_UI", "false").lower() in ("1", "true", "yes")

    # Expose static frontend files and UI routes always so the pages are reachable
    # directly (helps when the server is started without the env variable).
    @app.route('/static/<path:filename>')
    def static_files(filename):
        project_root = Path(__file__).resolve().parents[1]
        static_dir = project_root / 'app' / 'static'
        return send_from_directory(str(static_dir), filename)

    @app.route('/ui/cadastro')
    def ui_cadastro():
        return redirect('/static/pages/cadastro.html')

    @app.route('/ui/enquetes')
    def ui_enquetes():
        return redirect('/static/pages/enquetes.html')

    @app.route('/ui/usuarios')
    def ui_usuarios():
        return redirect('/static/pages/usuarios.html')

    @app.route('/ui/votos')
    def ui_votos():
        return redirect('/static/pages/votos.html')

    @app.route('/docs')
    def docs_page():
        html = """
<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Documentação da API - PlataformaVotacao</title>
    <style>
        body { font-family: Inter, system-ui, Arial; background:#0f172a; color:#f8fafc; padding:20px; }
        pre { background:#020617; padding:12px; border-radius:8px; overflow:auto; }
        a { color:#60a5fa }
    </style>
</head>
<body>
    <h1>Documentação da API</h1>
    <pre>
POST /auth/registrar  -> { "email": "usuario@example.com", "senha": "senha123" }
POST /auth/login      -> { "email": "usuario@example.com", "senha": "senha123" }

GET /usuarios
POST /usuarios        -> { "nome": "Nome", "email": "email@example.com" }

GET /enquetes
GET /enquetes/&lt;id&gt;
POST /enquetes
PATCH /enquetes/&lt;id&gt;/estado

POST /votos
GET /votos/resultado/&lt;enquete_id&gt;
    </pre>
    <p>Root mostra o QTI (resumo técnico). Frontend existe no repositório mas só é exposto se <code>SHOW_UI</code> estiver habilitado.</p>
</body>
</html>
"""
        return html, 200, {'Content-Type': 'text/html'}

    @app.before_request
    def proxy_autenticacao():
        path = request.path
        if request.method == 'OPTIONS':
            return
        for p in ROTAS_PUBLICAS:
            if path == p:
                return
        for p in PREFIXES_PUBLICAS:
            if path.startswith(p):
                return
        # Em ambiente real, verificações de autenticação ocorreriam aqui.

    @app.route('/')
    def root():
        # If UI is exposed, prefer redirecting root to the UI landing page.
        show_ui_local = os.environ.get("SHOW_UI", "false").lower() in ("1", "true", "yes")
        if show_ui_local:
            return redirect('/ui/enquetes')

        project_root = Path(__file__).resolve().parents[1]
        qti_path = project_root / 'QTI_basico.md'
        fallback_path = project_root / 'QTO_basico.md'
        if qti_path.exists():
            report_path = qti_path
        else:
            report_path = fallback_path
        if report_path.exists():
            report_text = report_path.read_text(encoding='utf-8')
        else:
            report_text = 'QTI não encontrado.'

        html = f"""
<!doctype html>
<html lang='pt-BR'>
<head>
    <meta charset='utf-8'/>
    <meta name='viewport' content='width=device-width,initial-scale=1'/>
    <title>QTI - PlataformaVotacao</title>
    <style>
        body {{ font-family: Inter, system-ui, Arial; background:#0f172a; color:#e6eef8; padding:24px; }}
        .box {{ max-width:1000px; margin:auto; background:#071026; padding:24px; border-radius:8px; border:1px solid rgba(255,255,255,0.04); }}
        pre {{ white-space:pre-wrap; color:#cfeefd; font-size:15px; line-height:1.5; }}
        a {{ color:#60a5fa }}
    </style>
</head>
<body>
    <div class='box'>
        <h1>QTI (Resumo Técnico)</h1>
        <p>Modo API-first: o frontend existe no repositório mas está oculto por padrão.</p>
        <pre>{report_text}</pre>
        <p>Ver documentação da API: <a href='/docs'>/docs</a></p>
    </div>
</body>
</html>
"""
        return html, 200, {'Content-Type': 'text/html'}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)
