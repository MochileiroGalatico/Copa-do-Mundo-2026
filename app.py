from flask import Flask, render_template, request, redirect
import sqlite3, requests

app = Flask(__name__)

# Criar Banco e Tabela
def criar_banco():

    conn = sqlite3.connect("bolao.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jogos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time_casa TEXT,
            time_fora TEXT,
            data TEXT
        )
    """)

    conn.commit()
    conn.close()

# Inserir Jogos
def inserir_jogos():

    conn = sqlite3.connect("bolao.db")

    cursor = conn.cursor()

    jogos = [
        ("Brasil", "Argentina", "15/06/2026"),
        ("França", "Alemanha", "16/06/2026"),
        ("Espanha", "Portugal", "17/06/2026")
    ]

    cursor.executemany("""
        INSERT INTO jogos (
            time_casa,
            time_fora,
            data
        )
        VALUES (?, ?, ?)
    """, jogos)

    conn.commit()
    conn.close()

# Página inicial
@app.route("/")
def home():
    return render_template("index.html")

# Página de jogos
@app.route("/jogos.html")
def jogos():

    conn = sqlite3.connect("bolao.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM jogos")

    lista_jogos = cursor.fetchall()

    conn.close()

    return render_template(
        "jogos.html",
        jogos=lista_jogos
    )

# Adicionar Jogo
@app.route("/adicionar-jogo.html", methods=["GET", "POST"])
def adicionar_jogo():

    if request.method == "POST":

        time_casa = request.form["time_casa"]
        time_fora = request.form["time_fora"]
        data = request.form["data"]

        conn = sqlite3.connect("bolao.db")

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO jogos (
                time_casa,
                time_fora,
                data
            )
            VALUES (?, ?, ?)
        """, (time_casa, time_fora, data))

        conn.commit()
        conn.close()

        return redirect("/jogos.html")

    return render_template("adicionar-jogo.html")

@app.route("/jogo_API")
def verJogo():
    url = "https://api.football-data.org/v4/matches"

    headers = {
        "X-Auth-Token": "232021694dcc49e198d10b644a72afa2"
    }

    response = requests.get(url, headers=headers)

    dados = response.json()
    
    return(dados)

if __name__ == "__main__":

    criar_banco()

    #inserir_jogos()

    app.run(debug=True)