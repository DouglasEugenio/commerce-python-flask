# backend/app.py
from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend')

def conectar_banco():
    caminho_banco = os.path.join(os.path.dirname(__file__), '..', 'database', 'ecommerce.db')
    conexao = sqlite3.connect(caminho_banco)
    conexao.row_factory = sqlite3.Row 
    return conexao

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos', methods=['GET', 'POST'])
def produtos():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    if request.method == 'POST':
        nome = request.form['nome']
        preco = request.form['preco']
        estoque = request.form['estoque']
        cursor.execute('INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)', (nome, preco, estoque))
        conexao.commit()
        conexao.close()
        return redirect('/produtos')

    cursor.execute('SELECT * FROM produtos')
    lista_produtos = cursor.fetchall()
    conexao.close()
    return render_template('produtos.html', produtos=lista_produtos)

@app.route('/vendas', methods=['GET', 'POST'])
def vendas():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    if request.method == 'POST':
        produto_id = request.form['produto_id']
        quantidade = int(request.form['quantidade'])
        cursor.execute('SELECT preco, estoque FROM produtos WHERE id = ?', (produto_id,))
        produto = cursor.fetchone()
        
        if produto and produto['estoque'] >= quantidade:
            preco_unitario = produto['preco']
            valor_total = preco_unitario * quantidade
            novo_estoque = produto['estoque'] - quantidade
            cursor.execute('INSERT INTO vendas (produto_id, quantidade, valor_total) VALUES (?, ?, ?)', (produto_id, quantidade, valor_total))
            cursor.execute('UPDATE produtos SET estoque = ? WHERE id = ?', (novo_estoque, produto_id))
            conexao.commit()
        
        conexao.close()
        return redirect('/vendas')

    cursor.execute('SELECT id, nome, preco, estoque FROM produtos WHERE estoque > 0')
    lista_produtos = cursor.fetchall()
    conexao.close()
    return render_template('vendas.html', produtos=lista_produtos)

# --- NOVA ROTA: CONSULTA DE COMPRAS ---
@app.route('/compras')
def compras():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    
    # O comando JOIN junta as informações das duas tabelas para mostrar o nome do produto
    cursor.execute('''
        SELECT vendas.id, produtos.nome, vendas.quantidade, vendas.valor_total, vendas.data_venda 
        FROM vendas 
        JOIN produtos ON vendas.produto_id = produtos.id
        ORDER BY vendas.data_venda DESC
    ''')
    lista_compras = cursor.fetchall()
    conexao.close()
    
    return render_template('compras.html', compras=lista_compras)

if __name__ == '__main__':
    app.run(debug=True)