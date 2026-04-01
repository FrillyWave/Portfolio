from flask import Flask, render_template

app = Flask(__name__)

 

projects = [
    {
        "title": "Etodo",
        "desc": "Développement d’une application web fullstack de gestion de tâches. "
                "Implémentation d’un système d’authentification avec JWT, gestion des comptes "
                "utilisateurs et opérations CRUD (création, suppression de tâches).",
        "stack": ["Frontend : HTML / CSS",
                 "Backend : NodeJS",
                 "Liaison Front/Back : JavaScript",
                 "Base de données : MySql"]
    },
    {
        "title": "Élios MNIST",
        "desc": "Implémentation d’un modèle de réseau de neurones avec PyTorch pour la "
                "reconnaissance de chiffres manuscrits (dataset MNIST). Conception d’une "
                "architecture simple (couches linéaires + ReLU), entraînement et évaluation "
                "du modèle."
    }
]

@app.route("/")
def home():
    return render_template("index.html", projects=projects) 

if __name__ == "__main__":
    app.run(debug=True)