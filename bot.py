from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def inicio():
    return "MilkBot funcionando!"

@app.route("/webhook", methods=["POST"])
def webhook():
    dados = request.get_json()

    print(dados)

    return "EVENT_RECEIVED", 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)