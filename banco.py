import sqlite3

conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL,
    prioridade TEXT NOT NULL
)
""")

produtos = [
    # CURVA A
    ("Leite Ninho", "Curva A", "A"),
    ("Ferrero Rocher", "Curva A", "A"),
    ("Rafaello", "Curva A", "A"),
    ("Ovomaltine", "Curva A", "A"),
    ("Oreo", "Curva A", "A"),
    ("Daus", "Curva A", "A"),
    ("Nutella", "Curva A", "A"),

    # CURVA B
    ("Granulado", "Curva B", "B"),
    ("Chocoboll", "Curva B", "B"),
    ("Chicletin", "Curva B", "B"),
    ("Coco ralado", "Curva B", "B"),
    ("Bolacha Maria", "Curva B", "B"),
    ("Paçoca", "Curva B", "B"),
    ("Snow Flakes", "Curva B", "B"),
    ("Caramelo salgado", "Curva B", "B"),
    ("Café", "Curva B", "B"),
    ("Cream cheese", "Curva B", "B"),
    ("Brownie", "Curva B", "B"),
    ("Suspiro", "Curva B", "B"),

    # SUFLAIR
    ("Massa mousse Suflair", "Suflair", "C"),
    ("Suflair ao leite", "Suflair", "C"),
    ("Suflair duo", "Suflair", "C"),

    # COPOS
    ("Copo 300 Balcão", "Copos", "C"),
    ("Copo 500 Balcão", "Copos", "C"),
    ("Copo 700 Balcão", "Copos", "C"),
    ("Copo 300 Delivery", "Copos", "C"),
    ("Copo 500 Delivery", "Copos", "C"),
    ("Copo 700 Delivery", "Copos", "C"),

    # TAMPAS
    ("Tampa 300 Balcão", "Tampas", "C"),
    ("Tampa 500 Balcão", "Tampas", "C"),
    ("Tampa 700 Balcão", "Tampas", "C"),
    ("Tampa 300 Delivery", "Tampas", "C"),
    ("Tampa 500 Delivery", "Tampas", "C"),

    # ITENS ESSENCIAIS
    ("Colher", "Essenciais", "A"),
    ("Canudo", "Essenciais", "A"),
    ("Guardanapo", "Essenciais", "A"),
    ("Interfolha", "Essenciais", "A"),
    ("Papel toalha", "Essenciais", "A"),
    ("Sacola iFood", "Essenciais", "A"),
    ("Suporte iFood", "Essenciais", "A"),
    ("Bobina térmica", "Essenciais", "A"),

    # CALDAS
    ("Morango", "Caldas", "B"),
    ("Maracujá", "Caldas", "B"),
    ("Banana", "Caldas", "B"),
    ("Framboesa", "Caldas", "B"),
    ("Pistache", "Caldas", "B"),

    # ALCOÓLICOS
    ("Jack", "Alcoólicos", "B"),
    ("Amarula", "Alcoólicos", "B"),
    ("Gin", "Alcoólicos", "B"),
    ("Seleta", "Alcoólicos", "B"),
    ("Groselha", "Alcoólicos", "B"),
]

cursor.executemany("""
INSERT OR IGNORE INTO produtos (nome, categoria, prioridade)
VALUES (?, ?, ?)
""", produtos)

conexao.commit()

cursor.execute("SELECT * FROM produtos")

for produto in cursor.fetchall():
    print(produto)

conexao.close()
