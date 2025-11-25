from config import arquivos_db
from auxiliares.criar_resposta import criar_resposta

def handle_get_arquivo(path):
    # Extrai o nome do arquivo da URL
    parts = path.split('/')
    if len(parts) < 3:
        return criar_resposta(400, "Bad Request", "Nome do arquivo nao especificado")
    
    nome_arquivo = parts[2] # pega o que vem depois de /arquivos/

    if nome_arquivo in arquivos_db:
        arquivo = arquivos_db[nome_arquivo]
        return criar_resposta(200, "OK", arquivo.conteudo, arquivo.tipo)
    else:
        return criar_resposta(404, "Not Found", "<h1>404 - Arquivo Nao Encontrado</h1>", "text/html")