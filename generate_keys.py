import subprocess

try:
    subprocess.run([
        "openssl", "req", "-x509", "-newkey", "rsa:4096",
        "-keyout", "server.key", "-out", "server.crt",
        "-days", "365", "-nodes",
        "-subj", "/C=BR/ST=RJ/L=Rio/O=Dev/CN=localhost"
    ], check=True)
    print("Certificados gerados com sucesso!")
except subprocess.CalledProcessError as e:
    print(f"Erro ao gerar certificados: {e}")