from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def contagem():

    conexao = sqlite3.connect("estoque.db")
    cursor = conexao.cursor()

    # Garante que a tabela de contagens exista
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contagens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produto_id INTEGER NOT NULL,
        quantidade REAL NOT NULL,
        data_hora TEXT NOT NULL
    )
    """)

    # Busca os produtos
    cursor.execute("""
    SELECT id, nome, categoria
    FROM produtos
    ORDER BY id
    """)

    produtos = cursor.fetchall()

    if request.method == "POST":

        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")

        for produto in produtos:

            produto_id = produto[0]
            quantidade = request.form.get(str(produto_id))

            if quantidade is not None and quantidade != "":

                cursor.execute("""
                INSERT INTO contagens (
                    produto_id,
                    quantidade,
                    data_hora
                )
                VALUES (?, ?, ?)
                """, (
                    produto_id,
                    quantidade,
                    data_hora
                ))

        conexao.commit()
        conexao.close()

        return render_template(
            "resultado.html",
            produtos=produtos,
            data_hora=data_hora,
            quantidades=request.form
        )

    conexao.close()

    return render_template(
        "contagem.html",
        produtos=produtos
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )