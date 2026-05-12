import requests

BASE_URL = "http://localhost:8000"

TOKEN = ""

def menu():
    while True:
        print("\n======================")
        print("     POLLY SYSTEM")
        print("======================")
        print("1 - Registrar")
        print("2 - Login")
        print("3 - Listar enquetes")
        print("4 - Criar enquete")
        print("5 - Votar em enquete")
        print("6 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            registrar()

        elif opcao == "2":
            login()

        elif opcao == "3":
            listar_enquetes()

        elif opcao == "4":
            criar_enquete()

        elif opcao == "5":
            votar()

        elif opcao == "6":
            break

def registrar():
    email = input("Email: ")
    senha = input("Senha: ")
    response = requests.post(
        f"{BASE_URL}/auth/registrar",
        json={
            "email": email,
            "senha": senha
        }
    )

    try:
        print(response.json())
    except Exception:
        print(response.text)

def login():
    global TOKEN
    email = input("Email: ")
    senha = input("Senha: ")

    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={
            "email": email,
            "senha": senha
        }
    )

    data = response.json()

    print(data)

    if "token" in data:
        TOKEN = data["token"]
        print("Login realizado com sucesso!")

def listar_enquetes():
    response = requests.get(
        f"{BASE_URL}/enquetes",
        headers={
            "Authorization": f"Bearer {TOKEN}"
        }
    )

    print(response.json())


def criar_enquete():
    titulo = input("Titulo: ")
    descricao = input("Descricao: ")
    criador_id = input("Criador ID (numero): ")
    opcoes = input("Opcoes (separe por vírgula): ").split(",")

    response = requests.post(
        f"{BASE_URL}/enquetes",
        json={
            "titulo": titulo,
            "descricao": descricao,
            "criador_id": int(criador_id),
            "opcoes": [o.strip() for o in opcoes if o.strip()]
        },
        headers={"Authorization": f"Bearer {TOKEN}"}
    )
    try:
        print(response.json())
    except Exception:
        print(response.text)


def votar():
    enquete_id = input("Enquete ID: ")
    opcao_id = input("Opcao ID: ")
    usuario_id = input("Usuario ID: ")
    response = requests.post(
        f"{BASE_URL}/votos",
        json={
            "enquete_id": int(enquete_id),
            "opcao_id": int(opcao_id),
            "usuario_id": int(usuario_id),
        },
        headers={"Authorization": f"Bearer {TOKEN}"}
    )
    try:
        print(response.json())
    except Exception:
        print(response.text)

menu()