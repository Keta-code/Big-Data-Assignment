import sqlite3

connection = sqlite3.connect('books.db')
cursor = connection.cursor()

cursor.execute('SELECT * FROM titles')

print('Column names:')
for column in cursor.description:
    print(column[0], end='  ')
print('\n')

rows = cursor.fetchall()

for column in cursor.description:
    print(f'{column[0]:<15}', end='')
print()

print('-' * 15 * len(cursor.description))

for row in rows:
    for value in row:
        print(f'{value:<15}', end='')
    print()

connection.close()
