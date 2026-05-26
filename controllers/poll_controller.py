from app.dependencies import enquete_service


class PollController:
    def list_polls(self):
        return enquete_service.listar_enquetes()

    def get_poll(self, poll_id: int):
        return enquete_service.buscar_enquete(poll_id)

    def create_poll(self, titulo: str, descricao: str, criador_id: int, opcoes_texto: list):
        return enquete_service.criar_enquete(titulo=titulo, descricao=descricao, criador_id=criador_id, opcoes_texto=opcoes_texto)

    def create_poll_with_state(self, titulo: str, descricao: str, criador_id: int, opcoes_texto: list, estado: str = None):
        return enquete_service.criar_enquete(titulo=titulo, descricao=descricao, criador_id=criador_id, opcoes_texto=opcoes_texto, estado=estado)

    def change_state(self, poll_id: int, novo_estado: str):
        return enquete_service.mudar_estado(poll_id, novo_estado)
