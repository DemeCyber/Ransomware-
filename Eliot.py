import os
from cryptography.fernet import Fernet

# Lê a chave gerada anteriormente
if not os.path.exists("chave.key"):
    print("Erro: arquivo 'chave.key' não encontrado!")
    exit()

with open("chave.key", "rb") as chave_file:
    secret_key = chave_file.read()

fernet = Fernet(secret_key)
files = []

# Lista os arquivos do diretório (ignorando scripts .py e a chave)
for file in os.listdir():
    if file.endswith(".py") or file == "chave.key":
        continue
    if os.path.isfile(file):
        files.append(file)

# Descriptografa todos os arquivos
for file in files:
    with open(file, "rb") as f:
        conteudo = f.read()
    try:
        conteudo_decrypted = fernet.decrypt(conteudo)
        with open(file, "wb") as f:
            f.write(conteudo_decrypted)
        print(f"Arquivo descriptografado: {file}")
    except Exception as e:
        print(f"Erro ao descriptografar {file}: {e}")

print("Todos os arquivos foram processados!")
