#O código do seu programa vai ser desenvolvido aqui. Siga o README.md cuidadosamente!
listaDeProdutos = []

def cadastrarProduto():
    print("Você escolheu: Cadastrar produto")
    codigo = int(input("Digite o código do produto:"))
    nome = input("Digite o nome do produto:")
    preco = float(input("Digite o preço do produto:R$"))
    categoria = input("Digite a categoria do produto:")
    quantidade = int(input("Quantidade em estoque do produto: "))
    produto = [codigo,nome,preco,categoria,quantidade]
    listaDeProdutos.append(produto)
    print("Produto cadastrado com sucesso!")

def listarProdutos():
    print("Você escolheu: Listar produtos")
    for produto in listaDeProdutos:
        print("Código do produto: ",produto[0])
        print("Nome do produto: ", produto[1])
        print("Preço do produto: ", produto[2])
        print("Categoria do produto: ", produto[3])
        print("Quantidade em estoque: ", produto[4])
        print("=============")
        
def addQuantidade():
    print("Você escolheu: Adicionar quantidade em estoque")
    codigo = int(input("Código do produto que deseja atualizar: "))
    for produto in listaDeProdutos:
        if produto[0] == codigo:
            quantidade = int(input("Digite a quantidade para adicionar"))
            produto[4] += quantidade
            print("A quantidade em estoque desse produto agora é: ",produto[4])
        
def removeQuantidade():
    print("Você escolheu: Remover quantidade em estoque")
    codigo = int(input("Código do produto que deseja atualizar: "))
    for produto in listaDeProdutos:
        if produto[0] == codigo:
            quantidade = int(input("Digite a quantidade para remover: "))
            if quantidade <= produto[4]:
                produto[4] -= quantidade
                print("A quantidade em estoque desse produto agora é: ",produto[4])
            else:
                print("Quantidade insuficiente em estoque!")
        
def excluirProduto():
    print("Você escolheu: Excluir produto")
    codigo = int(input("Código do produto que deseja excluir: "))
    for produto in listaDeProdutos:
        if produto[0] == codigo:
            listaDeProdutos.remove(produto)
            print("Produto excluído com sucesso!")
            break
        
def consultarProduto(codigo):
    for produto in listaDeProdutos:
        if(codigo == produto[0]):
            return produto
    return None
        
def relatorio():
    for produto in listaDeProdutos:
        print(produto[0],"Nome: ",produto[1],"Preço: ", produto[2],"Quantidade: ",produto[3],"Categoria: ",produto[4]) 
        
opcao = -1
while(opcao != 0):
    print("SISTEMA DE ESTOQUE")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Adicionar quantidade em estoque")
    print("4 - Remover quantidade em estoque")
    print("5 - Excluir produto")
    print("6 - Consultar produto")
    print("7 - Relatório de produtos")
    print("0 - Sair do programa")
    opcao = int(input("Digite a opção desejada:"))
    if opcao == 1:
        cadastrarProduto()
    elif opcao == 2:
        listarProdutos()
    elif opcao == 3:
        addQuantidade()
    elif opcao == 4:
        removeQuantidade()
    elif opcao == 5:
        excluirProduto()
    elif opcao == 6:
        codigo = int(input("Código p/ consultar:"))
        produto = consultarProduto(codigo)
        if produto != None:
            print("Produto: ",produto[1])
            print("Preço: ",produto[2])
            print("Categoria: ",produto[3])
            print("Quantidade: ",produto[4])
        else:
            print("Produto não encontrado")
    elif opcao == 7:
        relatorio()
    elif opcao == 0:
        print("Programa finalizado!")
        break
    else:
        print("Opção inválida!")
