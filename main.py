from funcoes import cadastrar, listar, remover_por_numero
def main():
    itens = []
    while True:
        print("\n[1] Cadastrar [2] Listar [3] remover [0] sair")
        op = input("Escolha: ").strip() 
        if op == "1":
            nome = input("item: ").strip()
            cadastrar(itens, nome)
        elif op == "2":
            listar(itens)
        elif op == "3":
         listar(itens)
         if itens:  
                try:
                    num = int(input("Número do item para remover: "))
                    remover_por_numero(itens, num)
                except ValueError:
                    print("✖ Digite um número válido.")

        elif op == "0":
            print("Até mais! ")
            break
        else:
            print("Opção inválida. ")

if __name__ == "__main__":
    main()