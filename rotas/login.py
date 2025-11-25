import json
import uuid
from auxiliares.criar_resposta import criar_resposta
from config import USUARIO_ADMIN, SENHA_ADMIN, tokens_validos

def handle_login(body):
    try:
        data = json.loads(body)
        username = data.get("username")
        password = data.get("password")

        if username == USUARIO_ADMIN and password == SENHA_ADMIN:
            # Gera token
            token = str(uuid.uuid4())
            tokens_validos[token] = username
                
            response_json = json.dumps({"token": token, "message": "Autenticado com sucesso"})
            return criar_resposta(200, "OK", response_json, "application/json")
        else:
            return criar_resposta(403, "Forbidden", json.dumps({"error": "Credenciais invalidas"}), "application/json")
    except json.JSONDecodeError:
        return criar_resposta(400, "Bad Request", "JSON invalido")
    except Exception as e:
        return criar_resposta(500, "Internal Server Error", str(e))