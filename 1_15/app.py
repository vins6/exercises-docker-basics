import os
from flask import Flask

app = Flask(__name__)

MESSAGE = os.environ.get("MESSAGE", "Bonjour depuis Docker !")
FICHIER = "/data/visites.log"


@app.route("/")
def accueil():
    with open(FICHIER, "a") as f:
        f.write("visite\n")

    # Compter les lignes = nombre de visites
    with open(FICHIER) as f:
        nombre = len(f.readlines())

    return f"{MESSAGE} - Nombre de visites : {nombre}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)