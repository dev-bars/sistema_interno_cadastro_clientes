# ==============================
# cadastro_clientes.py
# ==============================
# Sistema de cadastro de clientes com integração a produtos

from cadastro_produtos import carregar_produtos, listar_produtos, cadastrar_produto

# Função para carregar os clientes salvos no arquivo
def carregar_clientes():
    clientes = []
    try:
        with open("clientes.txt", "r") as arquivo:
            for linha in arquivo:
                nome, email, telefone, produto = linha.strip().split(";")
                clientes.append({
                    "nome": nome,
                    "email": email,
                    "telefone": telefone,
                    "produto": produto
                })
    except FileNotFoundError:
        pass
    return clientes


# Função para salvar os clientes no arquivo
def salvar_clientes(clientes):
    with open("clientes.txt", "w") as arquivo:
        for cliente in clientes:
            linha = f"{cliente['nome']};{cliente['email']};{cliente['telefone']};{cliente['produto']}\n"
            arquivo.write(linha)


# Função para cadastrar um novo cliente
def cadastrar_cliente(clientes):
    print("\n--- Cadastro de Novo Cliente ---")
    nome = input("Nome: ")
    email = input("E-mail: ")
    telefone = input("Telefone: ")

    # Carregar produtos disponíveis
    produtos = carregar_produtos()

    while True:
        listar_produtos(produtos)
        print("0. Cadastrar novo produto")
        try:
            opcao = int(input("Escolha o número do produto: "))
        except ValueError:
            print("❌ Digite um número válido.")
            continue
        if opcao == 0:
            novo_produto = cadastrar_produto(produtos)
            produto_escolhido = novo_produto['nome']
            break
        elif 1 <= opcao <= len(produtos):
            produto_escolhido = produtos[opcao - 1]['nome']
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

    cliente = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "produto": produto_escolhido
    }

    clientes.append(cliente)
    salvar_clientes(clientes)
    print(f"\n✅ Cliente {nome} cadastrado com sucesso com o produto '{produto_escolhido}'!\n")


# Função para listar todos os clientes
def listar_clientes(clientes):
    print("\n--- Lista de Clientes ---")
    if not clientes:
        print("Nenhum cliente cadastrado ainda.")
        return
    for i, cliente in enumerate(clientes, start=1):
        print(f"{i}. {cliente['nome']} - {cliente['email']} - {cliente['telefone']} - Produto: {cliente['produto']}")
    print("---------------------------\n")


# Função para alterar os dados de um cliente
def alterar_cliente(clientes):
    listar_clientes(clientes)
    if not clientes:
        return

    try:
        indice = int(input("Digite o número do cliente que deseja alterar: ")) - 1
        if indice < 0 or indice >= len(clientes):
            print("❌ Cliente não encontrado.\n")
            return

        cliente = clientes[indice]
        print(f"\nAlterando dados de: {cliente['nome']}")

        novo_nome = input(f"Novo nome (ou Enter para manter '{cliente['nome']}'): ")
        novo_email = input(f"Novo e-mail (ou Enter para manter '{cliente['email']}'): ")
        novo_telefone = input(f"Novo telefone (ou Enter para manter '{cliente['telefone']}'): ")

        # Perguntar se deseja alterar o produto
        alterar_produto = input("Deseja alterar o produto? (s/n): ").lower()
        if alterar_produto == "s":
            produtos = carregar_produtos()
            listar_produtos(produtos)
            print("0. Cadastrar novo produto")
            try:
                opcao = int(input("Escolha o número do produto: "))
                if opcao == 0:
                    novo_produto = cadastrar_produto(produtos)
                    cliente['produto'] = novo_produto['nome']
                elif 1 <= opcao <= len(produtos):
                    cliente['produto'] = produtos[opcao - 1]['nome']
            except ValueError:
                print("Entrada inválida. Produto mantido.")

        if novo_nome:
            cliente['nome'] = novo_nome
        if novo_email:
            cliente['email'] = novo_email
        if novo_telefone:
            cliente['telefone'] = novo_telefone

        salvar_clientes(clientes)
        print("\n✅ Dados do cliente atualizados com sucesso!\n")

    except ValueError:
        print("❌ Entrada inválida. Digite apenas números.\n")


# Função para excluir um cliente
def excluir_cliente(clientes):
    listar_clientes(clientes)
    if not clientes:
        return

    try:
        indice = int(input("Digite o número do cliente que deseja excluir: ")) - 1
        if indice < 0 or indice >= len(clientes):
            print("❌ Cliente não encontrado.\n")
            return

        cliente = clientes[indice]
        confirmacao = input(f"Tem certeza que deseja excluir '{cliente['nome']}'? (s/n): ")

        if confirmacao.lower() == 's':
            clientes.pop(indice)
            salvar_clientes(clientes)
            print("\n🗑️ Cliente excluído com sucesso!\n")
        else:
            print("Operação cancelada.\n")

    except ValueError:
        print("❌ Entrada inválida. Digite apenas números.\n")


# Função principal
def main():
    clientes = carregar_clientes()

    while True:
        print("=== MENU ===")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Alterar cliente")
        print("4 - Excluir cliente")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente(clientes)
        elif opcao == "2":
            listar_clientes(clientes)
        elif opcao == "3":
            alterar_cliente(clientes)
        elif opcao == "4":
            excluir_cliente(clientes)
        elif opcao == "5":
            print("Saindo... até logo! 👋")
            break
        else:
            print("Opção inválida, tente novamente!\n")


# Inicia o programa
if __name__ == "__main__":
    main()
