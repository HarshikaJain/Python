import sqlite3

# --- Student Table ---
db = sqlite3.connect('database.db')
cursorobj = db.cursor()

cursorobj.execute('''CREATE TABLE IF NOT EXISTS Student(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL, 
    age INTEGER,
    grade TEXT
)''')
db.commit()

# Insert one student
cursorobj.execute('INSERT OR IGNORE INTO Student(name, age, grade) VALUES(?,?,?)',
                  ('Alice', 20, 'A'))
db.commit()

# Insert multiple students
students_data = [
    ('Bob', 22, 'B'),
    ('Charlie', 23, 'C'),
    ('David', 21, 'A'),
    ('Eve', 20, 'B')
]
cursorobj.executemany('INSERT OR IGNORE INTO Student(name, age, grade) VALUES(?,?,?)', students_data)
db.commit()

# Delete student with id=1
cursorobj.execute('DELETE FROM Student WHERE id = ?', (1,))
db.commit()

# Update student name and grade
cursorobj.execute('UPDATE Student SET name = ? WHERE id=?', ("Govinthan", 2))
cursorobj.execute('UPDATE Student SET grade=? WHERE name=?', ("A+", "Bob"))
db.commit()

# Read and print all students
cursorobj.execute('SELECT * FROM Student')
data = cursorobj.fetchall()
for i in data:
    print(i)

# --- Employee Table ---
cur = db.cursor()
cur.execute('''CREATE TABLE IF NOT EXISTS employee(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    salary REAL
)''')
db.commit()

employees = [
    ('Amit', 'HR', 30000),
    ('Neha', 'IT', 45000),
    ('Raj', 'Finance', 40000),
    ('Simran', 'Sales', 35000),
    ('Vivek', 'IT', 50000)
]
cur.executemany('INSERT OR IGNORE INTO employee(name,department,salary) VALUES(?,?,?)', employees)
db.commit()

def update_department(emp_id, new_dept):
    cur.execute('UPDATE employee SET department=? WHERE id=?', (new_dept, emp_id))
    db.commit()

# Update Raj's department
update_department(3, 'Marketing')

# Search employee by name
cur.execute('SELECT * FROM employee WHERE name=?', ('Neha',))
print(cur.fetchall())

# Delete employee(s) with salary < 35000
cur.execute('DELETE FROM employee WHERE salary < 35000')
db.commit()

db.close()