import json
from pathlib import Path
from random import choice

###########################################################################

def ler(nome, dado=[]):
    arquivo = Path(f"{nome}.json")
    if arquivo.is_file():
        with open(f"{nome}.json", "r", encoding="utf-8") as file:
            return json.loads(file.read())
        
    else:
        with open(f"{nome}.json", "w", encoding="utf-8") as file:
            file.write(json.dumps(dado))
        return dado
    
def salvar(nome, dado):
    with open(f"{nome}.json", "w", encoding="utf-8") as file:
        file.write(json.dumps(dado))
    return 0

########################################################################

modelo = {
    "item" : [],
    "ultimo item sorteado" : "",
}

nome = "arquivo" # Nome do arquivo
dado = ler(nome, modelo)
while True:
    menu = str(input("Digite um comando >>> ")).strip().lower()

    if menu == "adicionar":
        tema = str(input("Informe o tema >>> ")).strip()
        if tema not in dado["item"]:
            dado["item"].append(tema)
            salvar(nome, dado)

    elif menu == "ultimo":
        print(f"O ultimo item sorteado foi -> {dado['ultimo item sorteado']}")

    elif menu == "sortear":
        if len(dado["item"]) > 0:
            dado["ultimo item sorteado"] = choice(dado["item"])
            salvar(nome, dado)
            print(f"Item sorteado -> {dado['ultimo item sorteado']}")
        
        else:
            print("Não há itens salvos...")

    elif menu == "sair":
        print("Finalizando o programa...")
        break

    elif menu == "ajuda":
        with open("ajuda.txt", "r", encoding="utf-8") as file:
            conteudo = file.read()
            print(conteudo)

    elif menu == "imprimir lista":
        if len(dado["item"]) > 0:
            print("<<< Lista de itens >>>")
            for i in dado["item"]:
                print(f"[ {i} ]")
        else:
            print("Não tem itens salvos...")

    elif menu == "pesquisar item":
        if len(dado["item"]) > 0:
            item = str(input("Informe o item para pesquisar >>> ")).strip()
            if item in dado["item"]:
                print("SIM...Este valor esta na lista")
            else:
                print("NÃO...Este valor não esta na lista")
        else:
            print("Não há itens salvos na lista...")

    else:
        print("ERRO. Comando inexistente... digite 'ajuda'")
