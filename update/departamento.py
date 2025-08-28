import sqlite3

conexao = sqlite3.connect('ricardaofather.db')

cursor = conexao.cursor()

# UPDATE

# (TABELA) coluna | valor pra apagar
cursor.execute("DELETE FROM funcionarios WHERE departamento = 'Marketing' ")

conexao.commit()