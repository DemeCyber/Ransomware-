import os
from cryptography.fernet import Fernet

# Gera a chave apenas se não existir
if not os.path.exists("chave.key"):
    key = Fernet.generate_key()
    with open("chave.key", "wb") as chave_file:
        chave_file.write(key)
    print("Chave gerada e salva em 'chave.key'.")
else:
    with open("chave.key", "rb") as chave_file:
        key = chave_file.read()
    print("Chave existente carregada de 'chave.key'.")

fernet = Fernet(key)
files = []

# Lista os arquivos do diretório (ignorando scripts .py e a chave)
for file in os.listdir():
    if file.endswith(".py") or file == "chave.key":
        continue
    if os.path.isfile(file):
        files.append(file)

# Criptografa todos os arquivos
for file in files:
    with open(file, "rb") as f:
        conteudo = f.read()
    conteudo_encrypted = fernet.encrypt(conteudo)
    with open(file, "wb") as f:
        f.write(conteudo_encrypted)
    print(f"Arquivo criptografado: {file}")

print("Todos os arquivos foram criptografados com sucesso!")
