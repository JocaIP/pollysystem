import pytest
import app.dependencies as deps
from app.services.enquete_service import GerenciamentoEnqueteService
from app.services.autenticacao_service import AutenticacaoService
from app.services.usuario_service import UsuarioService
from app.services.voto_service import ProcessamentoVotoService
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_services():
    deps.autenticacao_service = AutenticacaoService()
    deps.enquete_service = GerenciamentoEnqueteService()
    deps.usuario_service = UsuarioService()
    deps.voto_service = ProcessamentoVotoService(enquete_repo=deps.enquete_service.repo)
    yield


@pytest.fixture
def client():
    app = create_app()
    with app.test_client() as c:
        yield c