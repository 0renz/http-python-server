import json
from config import Arquivo, tokens_validos, arquivos_db
from auxiliares.criar_resposta import criar_resposta

def handle_post_arquivo(headers, body):

    auth_header = headers.get("Authorization")
    
    if not auth_header or auth_header not in tokens_validos:
         return criar_resposta(401, "Unauthorized", "Token de acesso invalido ou ausente")

    try:
        data = json.loads(body)
        nome = data.get("nome")
        conteudo = data.get("conteudo")
        tipo = data.get("tipo")

        if not nome or not conteudo or not tipo:
            return criar_resposta(400, "Bad Request", "Campos 'nome', 'conteudo' e 'tipo' sao obrigatorios")

        # Salvar na memória (substitui se ja existir)
        novo_arquivo = Arquivo(nome, conteudo, tipo)
        arquivos_db[nome] = novo_arquivo

        print(f"Arquivo salvo: {nome} ({tipo})")
        return criar_resposta(201, "Created", json.dumps({"message": "Arquivo criado/atualizado"}), "application/json")

    except json.JSONDecodeError:
        return criar_resposta(400, "Bad Request", "JSON invalido")
    except Exception as e:
        print(f"Erro interno: {e}")
        return criar_resposta(500, "Internal Server Error", str(e))