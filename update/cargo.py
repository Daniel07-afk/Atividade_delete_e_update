import sqlite3

conexao = sqlite3.connect('ricardaofather.db')

cursor = conexao.cursor()

# UPDATE

# (TABELA) coluna | valor alterado | quando acharmos o valor
cursor.execute("UPDATE funcionarios SET cargo = 'Analista'  WHERE pnome = 'Daniel'")

conexao.commit()
