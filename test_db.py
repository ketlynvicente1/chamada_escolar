import sqlite3
from datetime import date

DB = 'chamada.db'

con = sqlite3.connect(DB)
cur = con.cursor()

print('Conectado a', DB)

print('\nEstado inicial:')
for row in cur.execute('SELECT * FROM chamada'):
    print(row)

# Inserir
cur.execute('INSERT INTO chamada(nome_aluno,data,presente) VALUES(?,?,?)',
            ('__test__', str(date.today()), 1))
con.commit()
last_id = cur.lastrowid
print(f'\nInserido id={last_id}')

print('\nApós inserção:')
for row in cur.execute('SELECT * FROM chamada'):
    print(row)

# Atualizar
cur.execute('UPDATE chamada SET nome_aluno=?, presente=? WHERE id=?',
            ('__test_updated__', 0, last_id))
con.commit()
print(f'\nAtualizado id={last_id}')

print('\nApós atualização:')
for row in cur.execute('SELECT * FROM chamada'):
    print(row)

# Excluir
cur.execute('DELETE FROM chamada WHERE id=?', (last_id,))
con.commit()
print(f'\nExcluído id={last_id}')

print('\nEstado final:')
for row in cur.execute('SELECT * FROM chamada'):
    print(row)

con.close()
print('\nTeste concluído')
