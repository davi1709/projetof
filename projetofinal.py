import mysql.connector
from datetime import date

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha",
    database="loja"
)
cursor = con.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS loja")
cursor.execute("USE loja")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Produtos (
    ProdutoID INT PRIMARY KEY AUTO_INCREMENT,
    Nome VARCHAR(100) NOT NULL,
    Descricao VARCHAR(255),
    Quantidade INT,
    Preco DECIMAL(10,2)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Vendas (
    VendaID INT PRIMARY KEY AUTO_INCREMENT,
    ProdutoID INT,
    QuantidadeVendida INT,
    DataVenda DATE,
    FOREIGN KEY (ProdutoID) REFERENCES Produtos(ProdutoID)
)
""")

class Produto:
    def __init__(self, nome, descricao, quantidade, preco):
        self.nome = nome
        self.descricao = descricao
        self.quantidade = quantidade
        self.preco = preco

    def salvar(self):
        cursor.execute(
            "INSERT INTO Produtos (Nome, Descricao, Quantidade, Preco) VALUES (%s,%s,%s,%s)",
            (self.nome, self.descricao, self.quantidade, self.preco)
        )
        con.commit()

    @staticmethod
    def listar():
        cursor.execute("SELECT * FROM Produtos")
        return cursor.fetchall()

    @staticmethod
    def atualizar_quantidade(produto_id, nova_quantidade):
        cursor.execute("UPDATE Produtos SET Quantidade=%s WHERE ProdutoID=%s",
                       (nova_quantidade, produto_id))
        con.commit()

    @staticmethod
    def remover(produto_id):
        cursor.execute("DELETE FROM Produtos WHERE ProdutoID=%s", (produto_id,))
        con.commit()

class Venda:
    def __init__(self, produto_id, quantidade):
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.data = date.today()

    def registrar(self):
        cursor.execute(
            "INSERT INTO Vendas (ProdutoID, QuantidadeVendida, DataVenda) VALUES (%s,%s,%s)",
            (self.produto_id, self.quantidade, self.data)
        )
        cursor.execute(
            "UPDATE Produtos SET Quantidade = Quantidade - %s WHERE ProdutoID = %s",
            (self.quantidade, self.produto_id)
        )
        con.commit()

    @staticmethod
    def listar():
        cursor.execute("""
        SELECT v.VendaID, p.Nome, v.QuantidadeVendida, v.DataVenda
        FROM Vendas v
        JOIN Produtos p ON v.ProdutoID = p.ProdutoID
        """)
        return cursor.fetchall()

def menu():
    while True:
        print("\n1 - Cadastrar Produto")
        print("2 - Listar Produtos")
        print("3 - Atualizar Quantidade")
        print("4 - Remover Produto")
        print("5 - Registrar Venda")
        print("6 - Listar Vendas")
        print("0 - Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            nome = input("Nome: ")
            desc = input("Descrição: ")
            qtd = int(input("Quantidade: "))
            preco = float(input("Preço: "))
            Produto(nome, desc, qtd, preco).salvar()
        elif opcao == "2":
            for p in Produto.listar():
                print(p)
        elif opcao == "3":
            pid = int(input("ID do produto: "))
            qtd = int(input("Nova quantidade: "))
            Produto.atualizar_quantidade(pid, qtd)
        elif opcao == "4":
            pid = int(input("ID do produto: "))
            Produto.remover(pid)
        elif opcao == "5":
            pid = int(input("ID do produto: "))
            qtd = int(input("Quantidade vendida: "))
            Venda(pid, qtd).registrar()
        elif opcao == "6":
            for v in Venda.listar():
                print(v)
        elif opcao == "0":
            break
        else:
            print("Opção inválida")

menu()
con.close()
