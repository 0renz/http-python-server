import socket
import threading
from rotas.cliente import handle_client
from config import HOST, PORT

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind((HOST, PORT))
        server.listen()
        print(f"Servidor rodando em http://{HOST}:{PORT}")
        while True:
            client_sock, address = server.accept()
            # Cria uma thread para cada cliente para permitir múltiplas conexões
            thread = threading.Thread(target=handle_client, args=(client_sock, address))
            thread.start()
            
    except KeyboardInterrupt:
        print("\nServidor interrompido")
    except Exception as e:
        print(f"\n ERRO {e}")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()