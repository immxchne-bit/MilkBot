import sqlite3
from datetime import datetime

conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL,
    quantidade REAL NOT NULL,
    data_hora TEXT NOT NULL,
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
)
""")

cursor.execute("""
SELECT id, nome, categoria
FROM produtos
ORDER BY
    CASE categoria
        WHEN 'Curva A' THEN 1
        WHEN 'Curva B' THEN 2
        WHEN 'Suflair' THEN 3
        WHEN 'Copos' THEN 4
        WHEN 'Tampas' THEN 5
        WHEN 'Essenciais' THEN 6
        WHEN 'Caldas' THEN 7
        WHEN 'Alcoólicos' THEN 8
    END,
    id
""")

produtos = cursor.fetchall()

print("\n===== CONTAGEM WEST PLAZA =====\n")

categoria_atual = ""

for produto in produtos:

    produto_id = produto[0]
    nome = produto[1]
    categoria = produto[2]

    if categoria != categoria_atual:
        print(f"\n--- {categoria.upper()} ---")
        categoria_atual = categoria

    quantidade = float(input(f"{nome}: "))

    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")

    cursor.execute("""
    INSERT INTO contagens (produto_id, quantidade, data_hora)
    VALUES (?, ?, ?)
    """, (produto_id, quantidade, data_hora))

conexao.commit()
conexao.close()

print("\n✅ CONTAGEM FINALIZADA E SALVA!")