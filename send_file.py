import socket
import ssl
import os
import time

HOST = '127.0.0.1'
PORT = 8080
USAR_TLS = True      #
ARQUIVO_PARA_ENVIAR = "text.txt"

def enviar_arquivo():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    if USAR_TLS:
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        try:
            conn = context.wrap_socket(client_socket, server_hostname='localhost')
        except Exception as e:
            print(f"Erro no Handshake do Cliente: {e}")
            return
    else:
        conn = client_socket

    try:
        conn.connect((HOST, PORT))
        print(f"[*] Conectado ao servidor {HOST}:{PORT}")

        with open(ARQUIVO_PARA_ENVIAR, "rb") as f:
            dados = f.read(1024)
            while dados:
                conn.send(dados)
                dados = f.read(1024)

        #time.sleep(2)

        if USAR_TLS:
            print("[*] Enviando sinal de encerramento TLS (close_notify)...")

            try:
                conn = conn.unwrap()
            except Exception as e:
                print(f"Erro no encerramento da conexão TLS: {e}")
            # --------------------------

        print("[*] Envio concluído.")
    

    except Exception as e:
        print(f"Erro na conexão: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    enviar_arquivo()