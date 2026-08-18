import os 

def limpar_tela():
    """Limpa a tela do terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')


def nome():
    """Exibe o nome do programa."""
    print("\n\nBem vindo ao 𝕾𝖆𝖇𝖔𝖗 𝖓𝖆 𝖇𝖗𝖆𝖘𝖆!\n")


def exibir_opcao():
    """Exibe as opções do menu principal."""
    print("1 - Cadastrar restaurante")
    print("2 - Listar restaurante")
    print("3 - Ativar estado de restaurante")
    print("4 - Sair\n")


def voltar_ao_menu_principal():
    """Aguarda o usuário pressionar uma tecla e retorna ao menu principal."""
    input('\nDigite qualquer tecla para voltar ao menu principal: ')
    main()


def opcao_invalida():
    """Exibe uma mensagem informando que a opção escolhida é inválida."""
    print('\nOpção inválida')
    voltar_ao_menu_principal()


def exibir_subtitulo(texto):
    """Exibe um título na tela, acompanhado de linhas decorativas."""
    limpar_tela()
    linha = '-' * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    """Cadastra um novo restaurante na lista de restaurantes."""
    exibir_subtitulo("Cadastrar novo restaurante\n")

    nome_do_restaurante = input(
        'Digite o nome do restaurante que deseja cadastrar: '
    )

    categoria = input(
        f'Digite o nome da categoria de {nome_do_restaurante}: '
    )

    dados_do_restaurante = {
        'nome': nome_do_restaurante,
        'categoria': categoria,
        'ativo': False
    }

    listar_restaurantes.append(dados_do_restaurante)

    print(
        f'\nO restaurante {nome_do_restaurante} foi cadastrado com sucesso!'
    )

    voltar_ao_menu_principal()


def listar_restaurantes():
    """Exibe na tela todos os restaurantes cadastrados."""
    exibir_subtitulo('Listando os restaurantes\n')

    for restaurante in restaurante:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'

        print(
            f" - {nome_restaurante.ljust(20)} | "
            f"{categoria.ljust(20)} | {ativo}"
        )

    voltar_ao_menu_principal()


def encerrando_programa():
    """Exibe uma mensagem informando que o programa foi encerrado."""
    exibir_subtitulo("\n\nTerminamos por aqui!")


def main():
    """Inicia o programa e exibe o menu principal."""
    limpar_tela()
    nome()
    exibir_opcao()
    opcao_escolhida()


def alternar_estado():
    """Altera o estado de um restaurante entre ativado e desativado."""
    exibir_subtitulo('Alterando estado do restaurante')

    nome_restaurante = input(
        'Digite o nome do restaurante que deseja alterar o estado: '
    )

    restaurante_encontrado = False

    for restaurante in restaurante:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']

            if restaurante['ativo']:
                mensagem = (
                    f'O restaurante {nome_restaurante} '
                    'foi ativado com sucesso!'
                )
            else:
                mensagem = (
                    f'O restaurante {nome_restaurante} '
                    'foi desativado com sucesso!'
                )

            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante não foi encontrado.')

    voltar_ao_menu_principal()


def opcao_escolhida():
    """Recebe a opção do usuário e executa a função correspondente."""
    try:
        opcao = int(input('\n\nEscolha uma opção: '))

        print(f'\nVocê escolheu a opção: {opcao}')

        if opcao == 1:
            cadastrar_novo_restaurante()

        elif opcao == 2:
            listar_restaurantes()

        elif opcao == 3:
            alternar_estado()

        elif opcao == 4:
            encerrando_programa()

        else:
            opcao_invalida()

    except ValueError:
        opcao_invalida()
