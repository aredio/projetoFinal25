import sqlite3
import tkinter as tk
from tkinter import messagebox, simpledialog

# --- BANCO DE DADOS ---
conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        codigo INTEGER PRIMARY KEY,
        nome TEXT,
        preco REAL,
        categoria TEXT,
        quantidade INTEGER
    )
""")
conexao.commit()


# --- FUNÇÕES ---
def cadastrarProduto():
    codigo = simpledialog.askinteger("Cadastrar", "Digite o código do produto:")
    if codigo is None: return
    nome = simpledialog.askstring("Cadastrar", "Digite o nome do produto:")
    if nome is None: return
    preco = simpledialog.askfloat("Cadastrar", "Digite o preço do produto (R$):")
    if preco is None: return
    categoria = simpledialog.askstring("Cadastrar", "Digite a categoria do produto:")
    if categoria is None: return
    quantidade = simpledialog.askinteger("Cadastrar", "Quantidade em estoque:")
    if quantidade is None: return

    cursor.execute(
        "INSERT INTO produtos VALUES (?, ?, ?, ?, ?)",
        (codigo, nome, preco, categoria, quantidade)
    )
    conexao.commit()
    messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")


def listarProdutos():
    cursor.execute("SELECT * FROM produtos")
    listaDeProdutos = cursor.fetchall()

    if not listaDeProdutos:
        messagebox.showinfo("Listar Produtos", "Nenhum produto cadastrado.")
        return

    texto = ""
    for produto in listaDeProdutos:
        texto += f"Código: {produto[0]}\n"
        texto += f"Nome: {produto[1]}\n"
        texto += f"Preço: R$ {produto[2]:.2f}\n"
        texto += f"Categoria: {produto[3]}\n"
        texto += f"Quantidade: {produto[4]}\n"
        texto += "=============\n"

    messagebox.showinfo("Lista de Produtos", texto)


def addQuantidade():
    codigo = simpledialog.askinteger("Adicionar Estoque", "Código do produto:")
    if codigo is None: return

    cursor.execute("SELECT quantidade FROM produtos WHERE codigo = ?", (codigo,))
    resultado = cursor.fetchone()

    if resultado is not None:
        quantidade = simpledialog.askinteger("Adicionar Estoque", "Quantidade para adicionar:")
        if quantidade is None: return

        nova_quantidade = resultado[0] + quantidade
        cursor.execute(
            "UPDATE produtos SET quantidade = ? WHERE codigo = ?",
            (nova_quantidade, codigo)
        )
        conexao.commit()
        messagebox.showinfo("Sucesso", f"Nova quantidade em estoque: {nova_quantidade}")
    else:
        messagebox.showwarning("Aviso", "Produto não encontrado!")


def removeQuantidade():
    codigo = simpledialog.askinteger("Remover Estoque", "Código do produto:")
    if codigo is None: return

    cursor.execute("SELECT quantidade FROM produtos WHERE codigo = ?", (codigo,))
    resultado = cursor.fetchone()

    if resultado is not None:
        quantidade = simpledialog.askinteger("Remover Estoque", "Quantidade para remover:")
        if quantidade is None: return

        if quantidade <= resultado[0]:
            nova_quantidade = resultado[0] - quantidade
            cursor.execute(
                "UPDATE produtos SET quantidade = ? WHERE codigo = ?",
                (nova_quantidade, codigo)
            )
            conexao.commit()
            messagebox.showinfo("Sucesso", f"Nova quantidade em estoque: {nova_quantidade}")
        else:
            messagebox.showerror("Erro", "Quantidade insuficiente em estoque!")
    else:
        messagebox.showwarning("Aviso", "Produto não encontrado!")


def excluirProduto():
    codigo = simpledialog.askinteger("Excluir Produto", "Código do produto que deseja excluir:")
    if codigo is None: return

    cursor.execute("DELETE FROM produtos WHERE codigo = ?", (codigo,))
    conexao.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Sucesso", "Produto excluído com sucesso!")
    else:
        messagebox.showwarning("Aviso", "Produto não encontrado!")


def consultarProduto():
    codigo = simpledialog.askinteger("Consultar Produto", "Código para consultar:")
    if codigo is None: return

    cursor.execute("SELECT * FROM produtos WHERE codigo = ?", (codigo,))
    produto = cursor.fetchone()

    if produto is not None:
        texto = (
            f"Produto: {produto[1]}\n"
            f"Preço: R$ {produto[2]:.2f}\n"
            f"Categoria: {produto[3]}\n"
            f"Quantidade: {produto[4]}"
        )
        messagebox.showinfo("Resultado da Consulta", texto)
    else:
        messagebox.showwarning("Aviso", "Produto não encontrado!")


def relatorio():
    cursor.execute("SELECT * FROM produtos")
    listaDeProdutos = cursor.fetchall()

    if not listaDeProdutos:
        messagebox.showinfo("Relatório", "Nenhum produto cadastrado.")
        return

    texto = ""
    for produto in listaDeProdutos:
        texto += f"{produto[0]} | Nome: {produto[1]} | Preço: R$ {produto[2]:.2f} | Cat: {produto[3]} | Qtd: {produto[4]}\n"

    messagebox.showinfo("Relatório de Produtos", texto)


def sair():
    conexao.close()
    janela.destroy()


# --- MENU GRÁFICO (substitui o while) ---
janela = tk.Tk()
janela.title("Sistema de Estoque")
janela.geometry("600x360")

tk.Label(janela, text="SISTEMA DE ESTOQUE", font=("Arial", 14, "bold")).pack(pady=12)

tk.Button(janela, text="1 - Cadastrar produto", width=30, command=cadastrarProduto).pack(pady=3)
tk.Button(janela, text="2 - Listar produtos", width=30, command=listarProdutos).pack(pady=3)
tk.Button(janela, text="3 - Adicionar quantidade", width=30, command=addQuantidade).pack(pady=3)
tk.Button(janela, text="4 - Remover quantidade", width=30, command=removeQuantidade).pack(pady=3)
tk.Button(janela, text="5 - Excluir produto", width=30, command=excluirProduto).pack(pady=3)
tk.Button(janela, text="6 - Consultar produto", width=30, command=consultarProduto).pack(pady=3)
tk.Button(janela, text="7 - Relatório de produtos", width=30, command=relatorio).pack(pady=3)
tk.Button(janela, text="0 - Sair do programa", width=30, command=sair).pack(pady=12)

janela.protocol("WM_DELETE_WINDOW", sair)
janela.mainloop()