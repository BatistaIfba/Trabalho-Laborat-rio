import json
import os

def carregar():
    if not os.path.exists("DB.json"):
        return []
    try:
        with open("DB.json", "r") as f:
            return json.load(f)
    except Exception as e:
        print("Não foi possivel carregar o arquivo json.")
        print(f"Erro: {e}")
        return []
    
def salvar(lista):
    try:
        with open("DB.json", "w") as f:
            json.dump(lista, f, indent=4)
        print("Salvamento concluido com sucesso.")
    except Exception as e:
        print("Não foi possivel salvar as alterações no arquivo json.")
        print(f"Erro: {e}")

def main():
    db = carregar()
    while True:
        os.system("cls")
        print("============================")
        print("    Catalogador de Jogos")
        print("============================")
        print("1 - Listar jogos catalogados")
        print("2 - Adicionar novo jogo")
        print("3 - Pesquisar jogo por ID")
        print("4 - Atualizar jogo")
        print("5 - Deletar jogo")
        print("0 - Sair")
        opc = input("Digite uma opção: ")
        if opc == "1":
            listar(db)
            input("Pressione ENTER para continuar.")
        elif opc == "2":
            print("Infome o nome do jogo: ")
            nome = verificar_texto() 
            print("Informe o ano de lançamento: ")
            ano_lancamento = verificar_int()
            print("Informe o nome do estudio: ")
            estudio = verificar_texto()
            print("Infome a sua nota: ")
            nota = verificar_int()
            print("Escreva uma breve resenha sobre oque você achou do jogo: ")
            analise = verificar_texto()
            criar(db, nome, ano_lancamento, estudio, nota, analise)
            salvar(db)
            input("Pressione ENTER para continuar.")
        elif opc == "3":
            print("Informe o ID do jogo: ")
            id = verificar_int()
            ler(db, id)
            input("Pressione ENTER para continuar.")
        elif opc == "4":
            print("Informe o ID do jogo: ")
            id = verificar_int()
            print("1 - Nome")
            print("2 - Ano de Lançamento")
            print("3 - Estudio")
            print("4 - Nota")
            print("5 - Analise")
            while True:
                esc = input("Qual informação deseja atualizar? ")
                if esc == "1":
                    tipo_informacao = "nome"
                    break
                elif esc == "2":
                    tipo_informacao = "ano_lancamento"
                    break
                elif esc == "3":
                    tipo_informacao = "estudio"
                    break
                elif esc == "4":
                    tipo_informacao = "nota"
                    break
                elif esc == "5":
                    tipo_informacao = "analise"
                    break
                else:
                    print("Opçao inválida!")
            print("Informe o dado atualizado: ")
            nova_informacao = verificar_int() if tipo_informacao == "ano_lancamento" or tipo_informacao == "nota" else verificar_texto()
            atualizar(db, id, tipo_informacao, nova_informacao)
            salvar(db)
            input("Pressione ENTER para continuar.")
        elif opc == "5":
            print("Informe o ID do jogo: ")
            id = verificar_int()
            deletar(db, id)
            salvar(db)
            input("Pressione ENTER para continuar.")
        elif opc == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida!")
            input("Pressione ENTER para continuar.")

def criar(lista, nome, ano_lancamento, estudio, nota, analise):
    lista.append({
        "id": len(lista) + 1,
        "nome": nome,
        "ano_lancamento": ano_lancamento,
        "estudio": estudio,
        "nota": nota,
        "analise": analise
    })

def listar(lista):
    if not lista:
        print("Banco de dados vazio!")
    else:
        os.system("cls")
        print("============================")
        print(" Lista de jogos catalogados")
        print("============================")
        for cont, item in enumerate(lista, start=1):
            print(f"{cont}.NOME: {item['nome']} - ANO DE LANÇAMENTO: {item['ano_lancamento']}\nESTUDIO: {item['estudio']} - NOTA: {item['nota']} -  ID: {item['id']}\nSUA ANALISE: {item['analise']}\n")

def ler(lista, id):
    if not lista:
        print("Banco de dados vazio!")
    else:
        for item in lista:
            if item["id"] == id:
                print(f"\nNOME: {item['nome']} - ANO DE LANÇAMENTO: {item['ano_lancamento']}\nESTUDIO: {item['estudio']} - NOTA: {item['nota']} -  ID: {item['id']}\nSUA ANALISE: {item['analise']}\n")
                return
        print("Não foi encontrado um jogo com o ID informado!.")

def atualizar(lista, id, tipo_informacao, nova_informacao):
    if not lista:
        print("Banco de dados vazio!")
    else:
        for item in lista:
            if item["id"] == id:
                item[tipo_informacao] = nova_informacao
                print("Atualização realizada com sucesso!.")
                return
        print("Não foi encontrado um jogo com o ID informado!.")

def deletar(lista, id):
    if not lista:
        print("Banco de dados vazio!")
    else:
        for item in lista:
            if item["id"] == id:
                lista.remove(item)
                print("Deletado com sucesso!")
                return
        print("Não foi encontrado jogo com o ID informado!.")

def verificar_int():
    while True:
        try:
            num = int(input())
            return num
        except Exception:
            print("ERRO! Digite um número!")

def verificar_texto():
    while True:
        txt = input()
        if txt.strip() == "":
            print("Erro! Digite algo!")
        else:
            return txt


if __name__ == "__main__":
    main()