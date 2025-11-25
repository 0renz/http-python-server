from auxiliares.criar_resposta import   criar_resposta
from auxiliares.parse_request import    parse_request
from rotas.login import         handle_login
from rotas.post_arquivo import  handle_post_arquivo
from rotas.get_arquivo import   handle_get_arquivo
from config import BUFFER_SIZE

def handle_client(client_socket, address):
    print(f"{address} conectado")
    
    keep_alive = True

    while keep_alive:
        try:
            # Recebe dados do socket
            request_data = client_socket.recv(BUFFER_SIZE)
            
            if not request_data:
                break # Conexão fechada pelo cliente

            request = parse_request(request_data)
            
            if not request:
                break

            method = request['method']
            path = request['path']
            headers = request['headers']
            body = request['body']

            print(f"[{address}] {method} {path}")

            # Roteamento
            response = b"" # Resposta padrão vazia

            if method == "POST" and path == "/login":
                response = handle_login(body)
            elif method == "POST" and (path == "/arquivos" or path == "/arquivos/"):
                response = handle_post_arquivo(headers, body)
            elif method == "GET" and path.startswith("/arquivos/"):
                response = handle_get_arquivo(path)
            else:
                response = criar_resposta(404, "Not Found", "Rota nao encontrada")

            # Envia a resposta
            client_socket.sendall(response) # Envia toda a resposta (sendall)

            # Verifica cabeçalho Connection (Requisito Extra)
            conn_header = headers.get("Connection", "").lower()
            if conn_header == "close":
                keep_alive = False

        except Exception as e:
            print(f"[ERRO] {e}")
            keep_alive = False

    client_socket.close()
    print(f"[CONEXAO FECHADA] {address} desconectado.")