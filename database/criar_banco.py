# database/criar_banco.py
import sqlite3
import os

# Define o caminho onde o arquivo do banco de dados será salvo
caminho_banco = os.path.join(os.path.dirname(__file__), 'ecommerce.db')

def inicializar_banco():
    # Conecta ao banco de dados (se o arquivo não existir, o Python cria automaticamente)
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()

    # Criação da Tabela de Produtos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        )
    ''')

    # Criação da Tabela de Vendas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto_id INTEGER,
            quantidade INTEGER NOT NULL,
            valor_total REAL NOT NULL,
            data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(produto_id) REFERENCES produtos(id)
        )
    ''')

    # Salva as alterações e fecha a conexão
    conexao.commit()
    conexao.close()
    print("Banco de dados criado com sucesso na pasta 'database'!")

# Executa a função
if __name__ == '__main__':
    inicializar_banco()