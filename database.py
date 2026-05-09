
import sqlite3
con = sqlite3.connect("grading.db")
cur = con.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,department TEXT,semester INTEGER)""")
cur.execute("""
CREATE TABLE IF NOT EXISTS marks(mark_id INTEGER PRIMARY KEY AUTOINCREMENT,student_id INTEGER,subject TEXT,marks INTEGER,grade TEXT)""")
con.commit()
print("Database created")
