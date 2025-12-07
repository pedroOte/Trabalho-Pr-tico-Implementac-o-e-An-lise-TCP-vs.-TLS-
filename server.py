import socket
import ssl
import os


HOST = '127.0.0.1'  
PORT = 8080
USAR_TLS = True  

def iniciar_servidor():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    
    print(f"[*] Servidor ouvindo em {HOST}:{PORT} (TLS={USAR_TLS})")

    context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)

    if USAR_TLS:
        dir_atual = os.path.dirname(os.path.abspath(__file__))
        cert_path = os.path.join(dir_atual, "server.crt")
        key_path = os.path.join(dir_atual, "server.key")

        print(f"Carregando certificado de: {cert_path}")
        print(f"Carregando chave de: {key_path}")

        context.load_cert_chain(certfile=cert_path, keyfile=key_path)

    while True:
        try:
            conn, addr = server_socket.accept()
            
            
            if USAR_TLS:
                try:
                    conn = context.wrap_socket(conn, server_side=True)
                except ssl.SSLError as e:
                    print(f"Erro de SSL: {e}")
                    conn.close()
                    continue

            print(f"[*] Conexão aceita de {addr}")
            
            if USAR_TLS:
                with open("received_file_with_TLS.txt", "wb") as f:
                    while True:
                        try:
                            dados = conn.recv(1024)
                            if not dados:
                                break
                            f.write(dados)
                        # Possíveis erros 
                        except ConnectionResetError:
                            print("[!] O cliente desconectou forçadamente. (Download considerado concluído)")
                            break
                        except ssl.SSLEOFError:
                            print("[!] Corte abrupto de SSL. (Download considerado concluído)")
                            break
            else:
                with open("received_file_with_TCP.txt", "wb") as f:
                    while True:
                        dados = conn.recv(1024)
                        if not dados:
                            break
                        f.write(dados)

            if USAR_TLS:
                try:
                    conn.unwrap()
                except Exception as e:
                    pass
            
            print("[*] Arquivo recebido com sucesso.")
            conn.close()
            
        except Exception as e:
            print(f"Erro: {e}")

ARQUIVO_PARA_ENVIAR = "text.txt"


if __name__ == "__main__":
    iniciar_servidor()