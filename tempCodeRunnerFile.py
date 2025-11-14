import os
from cryptography.fernet import Fernet

files = []

# Lê a chave gerada anteriormente
with open("chave.key", "rb") as chave:
    secret_key = chave.read()

# Lista os arquivos do diretório
for file in os.listdir():
    # ignora arquivos .py e a chave
    if file.endswith(".py") or file == "chave.key":
        continue

    if os.path.isfile(file):
        files.append(file)

# Descriptografa todos os arquivos
for file in files:
    with open(file, "rb") as arquivo:
        conteudo = arquivo.read()

    conteudo_decrypted = Fernet(secret_key).decrypt(conteudo)

    with open(file, "wb") as arquivo:
        arquivo.write(conteudo_decrypted)
