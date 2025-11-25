def parse_request(request_data):
    try:
        # Decodifica bytes para string
        request_text = request_data.decode('utf-8')
        
        # Separa cabeçalhos do corpo
        if '\r\n\r\n' in request_text:
            headers_part, body_part = request_text.split('\r\n\r\n', 1)
        else:
            headers_part = request_text
            body_part = ""

        lines = headers_part.split('\r\n')
        request_line = lines[0].split()
        
        if len(request_line) < 2:
            return None

        method = request_line[0]
        path = request_line[1]

        # Transforma cabeçalhos em dicionário
        headers = {}
        for line in lines[1:]:
            if ': ' in line:
                key, value = line.split(': ', 1)
                headers[key] = value

        return {
            "method": method,
            "path": path,
            "headers": headers,
            "body": body_part
        }
    except Exception as e:
        print(f"Erro ao fazer parse da requisição: {e}")
        return None