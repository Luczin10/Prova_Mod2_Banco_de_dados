import sqlite3 as sacola
escolinha = sacola.connect("escolinha.db")
cur=escolinha.cursor()

def create():
    cur.execute("""CREATE IF NOT EXIST alunos(id INTEGER PRIMARY KEY AUTOINCREMENT," \
    "nome TEXT NOT NULL," \
    "idade INTEGER" \
    "email TEXT NOT NULL)""")

def inserir():
    cur.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Tutu Rosa", 69, "TutuPerdeO5050@gmail.com"))
    cur.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Caio Bruninho", 4, "Cariri@gmail.com"))
    cur.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("Lucas", 17, "Lucasscomparin17@gmail.com"))
    escolinha.commit()

def listar():
    cur.execute("SELECT * FROM alunos")
    print(cur.fetchall())

def listar_id():
    cur.execute("SELECT * FROM alunos WHERE id = '1'")
    print(cur.fetchall())
    escolinha.commit()

def tualizando():
    cur.execute("UPDATE alunos SET idade = '76' WHERE nome = 'Lucas'")
    escolinha.commit()

def deletar():
    cur.execute("DELETE FROM alunos WHERE id = '2'")
    cur.execute("SELECT * FROM alunos")
    print(cur.fetchall())
    escolinha.commit()

cur.close()
escolinha.close()
