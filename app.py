import random

from flask import Flask, request, render_template

from rps import determine_winner, options

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/hello", methods=["POST"])
def hello():
    return {"message": "Hello from Flask!"}

@app.route("/play", methods=["POST"])
def play():
    data = request.get_json()
    player = data["player"]
    computer = random.choice(options)
    winner = determine_winner(player, computer)
    return {"player": player, "computer": computer, "winner": winner}

if __name__ == "__main__":
    app.run(debug=True)
