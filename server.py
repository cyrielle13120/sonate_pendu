import random
from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "PTTn0Q44vXVdmq4V6LXA"  # clé de sessions

def getWord():
    with open("dictionnaire.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    line = lines[random.randint(0, len(lines) - 1)]
    return line.strip().split(";")[0].upper()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        session.clear()
        return render_template("index.html", started=False)

    if "word" not in session:
        session["name"]    = request.form.get("name", "Joueur")
        session["word"]    = getWord()
        session["guessed"] = []
        session["errors"]  = 0
    elif "letter" in request.form:
        letter = request.form["letter"].upper().strip()
        word   = session["word"]

        if len(letter) == 1 and letter.isalpha() and letter not in session["guessed"]:
            session["guessed"] = session["guessed"] + [letter]
            if letter not in word:
                session["errors"] = session["errors"] + 1

    word        = session["word"]
    guessed     = session["guessed"]
    errors      = session["errors"]
    max_errors  = 5

    display = [l if l in guessed else "_" for l in word]

    wrong = [l for l in guessed if l not in word]

    won  = all(l in guessed for l in word)
    lost = errors >= max_errors

    return render_template("index.html",
        started  = True,
        name     = session["name"],
        word     = word,
        display  = display,
        wrong    = wrong,
        errors   = errors,
        max_errors = max_errors,
        won      = won,
        lost     = lost,
        guessed  = guessed,
    )

if __name__ == "__main__":
    app.run(debug=True)