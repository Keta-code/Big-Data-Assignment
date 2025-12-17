import sqlite3

connection = sqlite3.connect('books.db')
cursor = connection.cursor()

cursor.execute('PRAGMA foreign_keys = ON;')

print('EXERCISE 17.1 (Books Database)\n')

print('a) Authors last names (descending):')
cursor.execute('SELECT last FROM authors ORDER BY last DESC;')
rows = cursor.fetchall()
for row in rows:
    print(row[0])
print()


print('b) Book titles (ascending):')
cursor.execute('SELECT title FROM titles ORDER BY title ASC;')
rows = cursor.fetchall()
for row in rows:
    print(row[0])
print()


print('c) INNER JOIN select all the books for a specific author:')
author_last = input('   Enter the author last name: ').strip()

cursor.execute("""
    SELECT t.title, t.copyright, t.isbn
    FROM authors a
    INNER JOIN author_ISBN ai ON a.id = ai.id
    INNER JOIN titles t ON ai.isbn = t.isbn
    WHERE a.last = ?
    ORDER BY t.title ASC;
""", (author_last,))

rows = cursor.fetchall()

if len(rows) == 0:
    print('   No books found for that author.\n')
else:
    print('\n   title | copyright | isbn')
    print('   ------------------------')
    for row in rows:
        print(f'   {row[0]} | {row[1]} | {row[2]}')
    print()


print('d) Insert a new author')
first = input('   Enter new author FIRST name: ').strip()
last = input('   Enter new author LAST name: ').strip()

cursor.execute('INSERT INTO authors (first, last) VALUES (?, ?);', (first, last))
new_author_id = cursor.lastrowid
connection.commit()

print(f'   Inserted author: {first} {last} (id = {new_author_id})\n')


print('e) Insert a new title for an author')

isbn = input('Enter new book ISBN (10 digits like 0123456789): ').strip()
title = input('Enter new book TITLE: ').strip()
edition = int(input('Enter edition (number): ').strip())
copyright_year = input('Enter copyright year (YYYY): ').strip()

cursor.execute("""
    INSERT INTO titles (isbn, title, edition, copyright)
    VALUES (?, ?, ?, ?);
""", (isbn, title, edition, copyright_year))

cursor.execute("""
    INSERT INTO author_ISBN (id, isbn)
    VALUES (?, ?);
""", (new_author_id, isbn))

connection.commit()

print('\n   Inserted new title and linked it to the new author.')
print(f'   Author id: {new_author_id}')
print(f'   ISBN: {isbn}')
print(f'   Title: {title}\n')

connection.close()
print('Done.')
