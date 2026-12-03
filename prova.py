ARQUIVO_PRODUTOS = "locacoes.txt"
VALOR_MAXIMO = 1_000_000_000
import ast
import math
import os

def escolha_veiculo():
    print("=" * 37)
    print("Categoria de Veículo")
    print("=" * 37)
    print("""
    1. Econômico
    2. Intermediàrio
    3. SUV
    4. Luxo
""")
    print("=" * 37)
    opcao = ler_inteiro("Selecione uma opção: ", minimo=1, maximo=4)
    print("=" * 37)
    return opcao





def inicio_do_sistema():
    print("=" * 37)
    print("Sistema de Gestão de Locação de Veículos")
    print("=" * 37)
    print("""
1. Cadastrar Locação
2. Listar Locações
3. Consultar Estastísticas
4. Sair
""")
    print("=" * 37)
    opcao = ler_inteiro("Selecione uma opção: ", minimo=1, maximo=4)
    print("=" * 37)
    return opcao






def adicionar_produto():
    print("Quantos dias de locação você deseja?")
    qtd_dias = ler_inteiro("Digite aqui: ", minimo=1, maximo=30)
    categoria = escolha_veiculo()
    if categoria == 1:
        categoria = "Econômico"
    if categoria == 2:
        categoria = "Intermediário"
    if categoria == 3:
        categoria = "SUV" 
    if categoria == 4:
        categoria = "Luxo"       
    with open("locacoes.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Dias: {qtd_dias} - Categoria: {categoria} \n")
    




def ler_texto(mensagem):
    """Pergunta até receber um texto não vazio."""
    while True:
        resposta = input(mensagem).strip()
        if resposta:
            return resposta
        print("A resposta não pode ficar em branco!")





def validar_resposta(mensagem, opcoes):
    """Pergunta até a resposta ser uma das opções. Devolve a resposta em maiúsculas.
    Ex.: validar_resposta("Deseja continuar? [S] [N]: ", ["S", "N"])"""
    opcoes = [str(op).upper() for op in opcoes]
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in opcoes:
            return resposta
        print(f"Digite uma opção válida! ({' / '.join(opcoes)})")



def listar():
    with open("locacoes.txt", "r", encoding="utf-8") as arquivo:
        for numero, linha in enumerate(arquivo, start=1):
            print(f"Locação {numero} - {linha.strip()}")




def repetir(operacao):
    """Executa a operação até o usuário responder que não deseja continuar."""
    while True:
        operacao()
        if validar_resposta("Deseja continuar? [S] [N]: ", ["S", "N"]) == "N":
            break
        print()





def ler_inteiro(mensagem, minimo=None, maximo=None, padrao=None):
    """Pergunta até receber um número inteiro dentro do intervalo.
    Se 'padrao' for informado, Enter vazio devolve esse valor."""
    while True:
        resposta = input(mensagem).strip()
        if not resposta and padrao is not None:
            return padrao
        try:
            numero = int(resposta)
        except ValueError:
            print("Digite um número inteiro!")
            continue
        if minimo is not None and numero < minimo:
            print(f"O valor deve ser no mínimo {minimo}!")
        elif maximo is not None and numero > maximo:
            print(f"O valor deve ser no máximo {maximo}!")
        else:
            return numero






def executar_opcao(opcao):
    if opcao == 1:
        repetir(adicionar_produto)

    elif opcao == 2:
        listar()
        input("\nPressione Enter para voltar ao menu...")
    elif opcao == 3:
        return


    elif opcao == 4:
        alterar_quantidade()





def executar():
    while True:
        opcao = inicio_do_sistema()

        if opcao == 4:
            print("Até logo!")
            break
        if opcao == 2:
            listar()
            break

        try:
            executar_opcao(opcao)
        except (KeyboardInterrupt, EOFError):
            raise
        except Exception as erro:
            print(f"\nOcorreu um erro inesperado: {erro}")
            print("A operação foi cancelada. Voltando ao menu...\n")















def repetir(operacao):
    """Executa a operação até o usuário responder que não deseja continuar."""
    while True:
        operacao()
        if validar_resposta("Deseja continuar? [S] [N]: ", ["S", "N"]) == "N":
            break
        print()






executar()
