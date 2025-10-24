# ==============================
# cadastro_produtos.py
# ==============================
# Sistema simples de cadastro de produtos
# Feito para integração com cadastro de clientes

# Função para carregar os produtos salvos no arquivo
def carregar_produtos():
    produtos = []
    try:
        with open("produtos.txt", "r") as arquivo:
            for linha in arquivo:
                nome, preco = linha.strip().split(";")
                produtos.append({
                    "nome": nome,
                    "preco": float(preco)
                })
    except FileNotFoundError:
        pass  # Se o arquivo não existir ainda, não faz nada
    return produtos


# Função para salvar os produtos no arquivo
def salvar_produtos(produtos):
    with open("produtos.txt", "w") as arquivo:
        for produto in produtos:
            linha = f"{produto['nome']};{produto['preco']}\n"
            arquivo.write(linha)


# Função para cadastrar um novo produto
def cadastrar_produto(produtos):
    print("\n--- Cadastro de Novo Produto ---")
    nome = input("Nome do produto: ")
    preco = float(input("Preço: ").replace(",", "."))

    produto = {"nome": nome, "preco": preco}
    produtos.append(produto)
    salvar_produtos(produtos)

    print(f"\n✅ Produto '{nome}' cadastrado com sucesso!\n")
    return produto  # retorna o produto recém cadastrado


# Função para listar produtos
def listar_produtos(produtos):
    print("\n--- Lista de Produtos ---")
    if not produtos:
        print("Nenhum produto cadastrado ainda.")
        return
    for i, produto in enumerate(produtos, start=1):
        print(f"{i}. {produto['nome']} - R$ {produto['preco']:.2f}")

