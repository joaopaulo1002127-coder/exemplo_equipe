def limpa_tela():
    import os
    os. system ("cls") 

def main():
    print ("sistema inicializado com sucesso ...")

    Produto={ 
        "codigo": "01",
        "nome": "camisa vermelha",
        "preço": 1.85,
        "quantidade": 2,
        "categoria": "roupa"
    }

    print(Produto["codigo"])
    print(Produto["nome"])
    print(Produto["quantidade"])
    print(Produto["categoria"])

limpa_tela()
main()