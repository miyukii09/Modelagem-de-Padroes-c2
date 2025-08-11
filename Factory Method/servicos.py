from abc import ABC, abstractmethod
from typing import List

# Interface para o Produto (Serviço)
class Servico(ABC):
    @abstractmethod
    def obter_nome(self) -> str:
        pass

    @abstractmethod
    def obter_preco(self) -> float:
        pass

    @abstractmethod
    def obter_conteudo(self) -> List[str]:
        pass

# Implementações concretas de serviços
class ServicoStreamingVideo(Servico):
    def obter_nome(self) -> str:
        return "Streaming de Vídeo"

    def obter_preco(self) -> float:
        return 29.90

    def obter_conteudo(self) -> List[str]:
        return ["Filmes HD", "Séries Exclusivas", "Documentários"]

class ServicoStreamingMusica(Servico):
    def obter_nome(self) -> str:
        return "Streaming de Música"

    def obter_preco(self) -> float:
        return 19.90

    def obter_conteudo(self) -> List[str]:
        return ["Músicas ilimitadas", "Playlists personalizadas", "Podcasts"]

class ServicoEBooks(Servico):
    def obter_nome(self) -> str:
        return "Biblioteca de E-Books"

    def obter_preco(self) -> float:
        return 24.90

    def obter_conteudo(self) -> List[str]:
        return ["E-books ilimitados", "Revistas digitais", "Audiolivros"]

# Interface para o Criador
class CriadorServico(ABC):
    @abstractmethod
    def factory_method(self) -> Servico:
        pass

    def descrever_servico(self) -> str:
        servico = self.factory_method()
        nome = servico.obter_nome()
        preco = servico.obter_preco()
        conteudo = ", ".join(servico.obter_conteudo())
        return f"Serviço: {nome}\nPreço: R${preco:.2f}\nConteúdo: {conteudo}"