import sqlite3
conn = sqlite3.connect('specimens.db')
print(conn.execute("SELECT * FROM records").fetchall())
conn.close()