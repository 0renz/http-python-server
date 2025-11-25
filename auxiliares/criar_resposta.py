
def criar_resposta(status_code, status_text, body="", content_type="text/plain"):
    
    header = f"HTTP/1.1 {status_code} {status_text}\r\n"
    header += f"Content-Type: {content_type}\r\n"
    header += f"Content-Length: {len(body.encode('utf-8'))}\r\n"
    header += "Connection: keep-alive\r\n" # Padrão HTTP/1.1
    header += "\r\n" # Linha em branco separando cabeçalho do corpo
    
    response = header + body
    return response.encode('utf-8')