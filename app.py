from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)
DB_PATH = '/tmp/specimens.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS records 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                 username TEXT, micro_size REAL, actual_size REAL)''')
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    init_db()
    result = None
    if request.method == 'POST':
        user = request.form.get('username')
        micro = float(request.form.get('micro_size', 0))
        mag = float(request.form.get('mag', 1))
        
        actual = micro / mag if mag != 0 else 0
        result = round(actual, 4)

        conn = sqlite3.connect(DB_PATH)
        conn.execute("INSERT INTO records (username, micro_size, actual_size) VALUES (?, ?, ?)",
                     (user, micro, result))
        conn.commit()
        conn.close()

    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(debug=True)

# For Vercel deployment
handler = app