import sqlite3

try:
    con = sqlite3.connect('cadastro_alunos.db')
    print("Conexão bem-sucedida!")
except sqlite3.Error as e:
    print("Erro ao conectar ao banco de dados:", e )

# criar tabela de horários
try:
    with con:
        cur = con.cursor()
        cur.execute(""" CREATE TABLE IF NOT EXISTS horarios(id INTEGER PRIMARY KEY AUTOINCREMENT,
        dia_semana TEXT, 
        horario_inicio TIME,
        horario_fim TIME) """ )

    print("Tabela de horários criada com sucesso!")

except sqlite3.Error as e:
    print("Erro ao conectar ao criar tabela de horários:", e)

    # criar tabela de alunos
try:
    with con:
        cur = con.cursor()
        cur.execute(""" CREATE TABLE IF NOT EXISTS alunos(id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT, 
        telefone NUMERIC,
        cpf NUMERIC,
        nome TEXT) """ )

    print("Tabela de alunos criada com sucesso!")

except sqlite3.Error as e:
    print("Erro ao conectar ao criar tabela de alunos:", e)