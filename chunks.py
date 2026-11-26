import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS students( 
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT,
                 age INTEGER,
                 branch TEXT)''')

cursor.execute('''INSERT INTO students (name,age,branch) 
                  VALUES (?, ?, ?)''',
                  ('surya',18,'cse'))
conn.commit()

cursor.execute('''SELECT name , branch FROM students WHERE age = ?''',18)
a = cursor.fetchone()
print(a)