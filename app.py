import os

restaurantes = [
    {'nome': 'Praça', 'categoria': 'Brasileira', 'ativo': False},
    {'nome': 'Pizza', 'categoria': 'Italiana', 'ativo': True},
    {'nome': 'Tutu', 'categoria': 'Brasileira', 'ativo': False}
]


def exibir_nome_do_programa():
    print('C&B Restaurant\n')


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')


def finalizar_app():
    exibir_subtitulo('Finalizar app')
    print('Programa finalizado!')


def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu principal: ')


def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu_principal()


def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    exibir_subtitulo('Cadastro novo restaurante')

    nome_do_restaurante = input(
        'Digite o nome do restaurante que deseja cadastrar: '
    )

    categoria = input(
        f'Digite o nome da categoria do restaurante '
        f'{nome_do_restaurante}: '
    )

    dados_do_restaurante = {
        'nome': nome_do_restaurante,
        'categoria': categoria,
        'ativo': False
    }

    restaurantes.append(dados_do_restaurante)

    print( f'O restaurante {nome_do_restaurante} ''foi cadastrado com sucesso!')

    voltar_ao_menu_principal()


def listar_restaurantes():
    exibir_subtitulo('Listando restaurantes')

    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'.ljust(20)}')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo']else 'Desativado'
        print(
            f'- {nome_restaurante.ljust(20)} | '
            f'{categoria.ljust(20)} | '
            f'{ativo}'
        )

    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    exibir_subtitulo('Alternando estado do restaurante')

    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante  == restaurante['nome']:
             restaurante_encontrado = True
             restaurante['ativo'] = not restaurante['ativo']
             mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
             print(mensagem)
   
    if not restaurante_encontrado:
        print('Restaurante não encontrado.')

    voltar_ao_menu_principal()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()

        elif opcao_escolhida == 2:
            listar_restaurantes()

        elif opcao_escolhida == 3:
           alternar_estado_restaurante()
        
        elif opcao_escolhida == 4:
            finalizar_app()
            return False

        else:
            opcao_invalida()

    except ValueError:
        opcao_invalida()

    return True


def main():
    while True:
        os.system('cls')

        exibir_nome_do_programa()
        exibir_opcoes()

        if not escolher_opcao():
            break


if __name__ == '__main__':
    main()