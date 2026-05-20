import os
import requests

BASE_URL = "http://localhost:8000"
TOKEN = ""


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title: str):
    print('\n' + '=' * 60)
    print(f'  {title}')
    print('=' * 60)


def prompt_text(prompt: str) -> str:
    value = input(f'{prompt}: ').strip()
    while not value:
        print('Entrada inválida. Por favor, tente novamente.')
        value = input(f'{prompt}: ').strip()
    return value


def prompt_int(prompt: str) -> int:
    while True:
        value = input(f'{prompt}: ').strip()
        if not value:
            print('Entrada inválida. Digite um número.')
            continue
        if not value.isdigit():
            print('Digite apenas números sem espaço ou vírgula.')
            continue
        return int(value)


def print_response(response):
    try:
        data = response.json()
        print(data)
    except ValueError:
        print(response.text)


def menu():
    clear_screen()
    print_header('POLLY SYSTEM - MENU')
    status = 'Autenticado' if TOKEN else 'Não autenticado'
    print(f'Status: {status}')
    print('1 - Registrar')
    print('2 - Login')
    print('3 - Listar enquetes')
    print('4 - Criar enquete')
    print('5 - Votar em enquete')
    print('6 - Sair')

    opcao = input('\nEscolha uma opção: ').strip()
    return opcao


def registrar():
    print_header('REGISTRAR USUÁRIO')
    email = prompt_text('Email')
    senha = prompt_text('Senha')

    try:
        response = requests.post(
            f"{BASE_URL}/auth/registrar",
            json={"email": email, "senha": senha},
            timeout=10,
        )
        print_response(response)
    except requests.exceptions.RequestException as error:
        print(f'Erro de conexão: {error}')


def login():
    global TOKEN
    print_header('LOGIN')
    email = prompt_text('Email')
    senha = prompt_text('Senha')

    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": email, "senha": senha},
            timeout=10,
        )
        data = response.json()
        print(data)
        if response.ok and 'token' in data:
            TOKEN = data['token']
            print('\nLogin realizado com sucesso!')
        else:
            print('\nFalha no login. Verifique seu email e senha.')
    except requests.exceptions.RequestException as error:
        print(f'Erro de conexão: {error}')
    except ValueError:
        print('Resposta inesperada do servidor.')


def listar_enquetes():
    print_header('ENQUETES DISPONÍVEIS')
    try:
        response = requests.get(
            f"{BASE_URL}/enquetes",
            headers={"Authorization": f"Bearer {TOKEN}"},
            timeout=10,
        )
        if response.ok:
            enquetes = response.json()
            if not enquetes:
                print('Nenhuma enquete encontrada.')
                return
            for enquete in enquetes:
                print('-' * 60)
                print(f"ID: {enquete.get('id')}")
                print(f"Título: {enquete.get('titulo')}")
                print(f"Descrição: {enquete.get('descricao')}")
                print(f"Estado: {enquete.get('estado')}")
                opcoes = enquete.get('opcoes') or []
                if opcoes:
                    print('Opções:')
                    for idx, opcao in enumerate(opcoes, start=1):
                        print(f"  {idx} - {opcao.get('texto')}")
        else:
            print('Erro ao listar enquetes:')
            print_response(response)
    except requests.exceptions.RequestException as error:
        print(f'Erro de conexão: {error}')


def criar_enquete():
    print_header('CRIAR ENQUETE')
    titulo = prompt_text('Título')
    descricao = prompt_text('Descrição')
    criador_id = prompt_int('Criador ID (número)')
    opcoes = prompt_text('Opções (separe por vírgula)').split(',')
    opcoes = [o.strip() for o in opcoes if o.strip()]

    if len(opcoes) < 2:
        print('É necessário informar pelo menos duas opções.')
        return

    try:
        response = requests.post(
            f"{BASE_URL}/enquetes",
            json={
                "titulo": titulo,
                "descricao": descricao,
                "criador_id": criador_id,
                "opcoes": opcoes,
            },
            headers={"Authorization": f"Bearer {TOKEN}"} if TOKEN else {},
            timeout=10,
        )
        if response.ok:
            print('\nEnquete criada com sucesso!')
            print_response(response)
        else:
            print('\nFalha ao criar enquete:')
            print_response(response)
    except requests.exceptions.RequestException as error:
        print(f'Erro de conexão: {error}')


def votar():
    if not TOKEN:
        print('Você precisa fazer login antes de votar.')
        return

    print_header('VOTAR EM ENQUETE')
    enquete_id = prompt_int('Enquete ID')
    opcao_id = prompt_int('Opção ID')
    usuario_id = prompt_int('Usuário ID')

    try:
        response = requests.post(
            f"{BASE_URL}/votos",
            json={
                "enquete_id": enquete_id,
                "opcao_id": opcao_id,
                "usuario_id": usuario_id,
            },
            headers={"Authorization": f"Bearer {TOKEN}"},
            timeout=10,
        )
        print_response(response)
    except requests.exceptions.RequestException as error:
        print(f'Erro de conexão: {error}')


def main():
    while True:
        opcao = menu()

        if opcao == '1':
            registrar()

        elif opcao == '2':
            login()

        elif opcao == '3':
            listar_enquetes()

        elif opcao == '4':
            criar_enquete()

        elif opcao == '5':
            votar()

        elif opcao == '6':
            print('\nSaindo...')
            break

        else:
            print('Opção inválida. Escolha um número entre 1 e 6.')


if __name__ == '__main__':
    main()