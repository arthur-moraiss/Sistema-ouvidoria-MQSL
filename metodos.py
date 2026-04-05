from operacoesbd import *
import os

# Escolher tipo de manifestação
types = {"1": "Reclamação", "2": "Sugestão", "3": "Elogio"}


def chooseType(types):
    while True:
        print("Escolha o tipo da manifestação:")
        print("1 - Reclamação")
        print("2 - Sugestão")
        print("3 - Elogio")
        option = input("Digite 1, 2 ou 3: ")
        if option in types:
            return types[option]
        else:
            print("Opção inválida. Tente novamente.")


def lerInteiro(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print('Digite uma opção válida!')


def lerTexto(msg):
    while True:
        texto = input(msg).strip()
        if texto:
            return texto
        print("Campo não pode estar vazio.")


def finalizarFuncao():
    input('\nPressione ENTER para continuar...')
    os.system('cls' if os.name == 'nt' else 'clear')


def listarManifestacoes(conexao):
    consulta = 'select * from reclamacoes'
    manifestacoes = listarBancoDados(conexao, consulta)

    if len(manifestacoes) > 0:
        print('''
---------------------------------------------------------------
ID  | TITULO               | STATUS       | DATA       
---------------------------------------------------------------''')
        for manifestacao in manifestacoes:
            print(f'{manifestacao[0]:<3} | {manifestacao[1]:<20} | {manifestacao[3]:<12} | {manifestacao[4]}')
    else:
        print('Nenhuma manifestação encontrada.')
    finalizarFuncao()


def adicionarManifestacao(conexao):
    tituloManifestacao = lerTexto('Digite o título da manifestação: ')
    descricaoManifestacao = lerTexto('Escreva a descrição da manifestação: ')

    tipoManifestacao = chooseType(types)

    consulta = 'insert into reclamacoes (titulo, descricao, status) values (%s, %s, %s)'
    dados = [tituloManifestacao, descricaoManifestacao, tipoManifestacao]

    codigoNovaManifestacao = insertNoBancoDados(conexao, consulta, dados)
    print(f'Manifestação adicionada com sucesso! O ID é {codigoNovaManifestacao}')
    finalizarFuncao()


def pesquisarManifestacaoID(conexao):
    codigoManifestacao = lerInteiro('Digite o ID da manifestação: ')

    consulta = 'select * from reclamacoes where id = %s'
    dados = [codigoManifestacao]

    manifestacao = listarBancoDados(conexao, consulta, dados)
    if len(manifestacao) > 0:
        print(f'''ID: {manifestacao[0][0]}
TITULO: {manifestacao[0][1]}
DESCRIÇÃO: {manifestacao[0][2]}
STATUS: {manifestacao[0][3]}
DATA: {manifestacao[0][4]}''')
    else:
        print('Nenhuma manifestação para o código informado.')
    finalizarFuncao()


def atualizarManifestacao(conexao):
    codigoManifestacao = lerInteiro('Digite o ID da manifestação a ser atualizada: ')
    novoTitulo = lerTexto('Digite o novo título: ')
    novaDescricao = lerTexto('Digite a nova descrição: ')

    print("Escolha o novo tipo:")
    novoStatus = chooseType(types)

    consulta = 'UPDATE reclamacoes set titulo = %s, descricao = %s, status = %s where id = %s'
    dados = [novoTitulo, novaDescricao, novoStatus, codigoManifestacao]

    linhasAfetadas = atualizarBancoDados(conexao, consulta, dados)

    if linhasAfetadas == 0:
        print("Não existe manifestação para o código informado.")
    else:
        print("Manifestação atualizada com sucesso!")
    finalizarFuncao()


def removerManifestacao(conexao):
    codigoManifestacao = lerInteiro('Digite o ID da manifestação a ser removida: ')
    consulta = 'delete from reclamacoes where id = %s'
    dados = [codigoManifestacao]

    linhasAfetadas = excluirBancoDados(conexao, consulta, dados)

    if linhasAfetadas == 0:
        print("Não existe manifestação para o código informado.")
    else:
        print("Manifestação removida com sucesso!")
    finalizarFuncao()


def quantidadeManifestacoes(conexao):
    consulta = 'select count(*) from reclamacoes;'
    manifestacoes = listarBancoDados(conexao, consulta)
    print("Atualmente tem(os)", manifestacoes[0][0], "manifestação(ões)")
    finalizarFuncao()


def sair(conexao):
    print('Obrigado por usar nosso APP!')
    input('\nPressione ENTER para sair...')


funcoes = {
    1: listarManifestacoes,
    2: adicionarManifestacao,
    3: pesquisarManifestacaoID,
    4: atualizarManifestacao,
    5: removerManifestacao,
    6: quantidadeManifestacoes,
    7: sair
}