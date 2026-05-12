from app.services.enquete_service import GerenciamentoEnqueteService
from app.services.autenticacao_service import AutenticacaoService
from app.services.usuario_service import UsuarioService
from app.services.voto_service import ProcessamentoVotoService

autenticacao_service = AutenticacaoService()
enquete_service = GerenciamentoEnqueteService()
usuario_service = UsuarioService()
voto_service = ProcessamentoVotoService(enquete_repo=enquete_service.repo)