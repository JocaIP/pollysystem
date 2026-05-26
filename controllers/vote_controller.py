from app.dependencies import voto_service


class VoteController:
    def register_vote(self, enquete_id: int, opcao_id: int, usuario_id: int):
        return voto_service.registrar_voto(enquete_id, opcao_id, usuario_id)

    def results(self, enquete_id: int):
        return voto_service.resultado_enquete(enquete_id)
