from parteFinal import *
opcao = 1

conexao = criarConexao('localhost','root','9013nhY$9013nhY$','ouvidoria')

while opcao != 7:
    print(f'''
{' SISTEMA DE OUVIDORIA ':=^30}
1 - Listar Reclamações
2 - Adicionar Reclamação
3 - Pesquisar Reclamação por ID
4 - Atualizar Reclamação
5 - Remover Reclamação
6 - Quantidade total de Reclamações
7 - Sair''')

    opcao = lerInteiro('\nDigite uma opcao: ')
    os.system('cls' if os.name == 'nt' else 'clear')

    if opcao in funcoes:
        funcoes[opcao](conexao)

    else:
        print("Opção Inválida!")

encerrarConexao(conexao)