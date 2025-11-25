arquivos_db = {}  # Simula um banco de dados em memória
tokens_validos = {} # Armazena tokens válidos

# Credenciais fixas
USUARIO_ADMIN = "admin"
SENHA_ADMIN = "senha123"

# Configurações do server
HOST = 'localhost'
PORT = 8080
BUFFER_SIZE = 4096

class Arquivo:
    def __init__(self, nome, conteudo, tipo):
        self.nome = nome
        self.conteudo = conteudo
        self.tipo = tipo

    def to_dict(self):
        return {
            "nome": self.nome,
            "conteudo": self.conteudo,
            "tipo": self.tipo
        }
