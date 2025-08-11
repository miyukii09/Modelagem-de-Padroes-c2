from servicos import CriadorServico, Servico, ServicoStreamingVideo, ServicoStreamingMusica, ServicoEBooks

# Criadores concretos
class CriadorStreamingVideo(CriadorServico):
    def factory_method(self) -> Servico:
        return ServicoStreamingVideo()

class CriadorStreamingMusica(CriadorServico):
    def factory_method(self) -> Servico:
        return ServicoStreamingMusica()

class CriadorEBooks(CriadorServico):
    def factory_method(self) -> Servico:
        return ServicoEBooks()

# Sistema de gerenciamento de assinaturas
class SistemaAssinaturas:
    def __init__(self):
        self.criadores = {
            "video": CriadorStreamingVideo(),
            "musica": CriadorStreamingMusica(),
            "ebooks": CriadorEBooks()
        }

    def selecionar_servico(self, tipo: str) -> str:
        criador = self.criadores.get(tipo.lower())
        if not criador:
            return f"Erro: Tipo de serviço '{tipo}' não encontrado!"
        return criador.descrever_servico()

# Uso
def main():
    sistema = SistemaAssinaturas()

    # Testando diferentes tipos de serviços
    print("=== Catálogo de Serviços ===")
    print(sistema.selecionar_servico("video"))
    print("\n" + sistema.selecionar_servico("musica"))
    print("\n" + sistema.selecionar_servico("ebooks"))
    print("\n" + sistema.selecionar_servico("jogos"))  # Tipo inválido

if __name__ == "__main__":
    main()