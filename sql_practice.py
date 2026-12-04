import sqlite3

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS expenses")
cur.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, date TEXT, category TEXT, amount REAL)")
cur.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)", ("2026-11-01","еда",250))
cur.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)", ("2026-11-02","транспорт",80))
cur.execute("INSERT INTO expenses (date, category, amount) VALUES (?, ?, ?)", ("2026-11-03","еда",320))
conn.commit()
cur.execute("SELECT * FROM expenses WHERE category = ?", ("еда",))
print(cur.fetchall())
cur.execute("SELECT * FROM expenses WHERE amount > ? ORDER BY amount DESC", (200,))
print(cur.fetchall())
cur.execute("SELECT SUM(amount) FROM expenses")
print(cur.fetchall())



conn.close()