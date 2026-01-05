from flask import Flask, request, render_template
import requests
import os

app = Flask(__name__)

# Clé secrète reCAPTCHA
RECAPTCHA_SECRET="6LdqpTssAAAAAM6W_dAvsoQ0ePgqVeoZxVOYlfvu"

@app.route("/")
def index():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    # Jeton envoyé par le client
    token = request.form.get("g-recaptcha-response")

    # Appel API Google reCAPTCHA
    res=requests.post("https://www.google.com/recaptcha/api/siteverify",
                data={"secret": RECAPTCHA_SECRET, "response": token},
                timeout=5).json() 
   

    # Analyse du résultat
    if res.get("success"):
        user = request.form.get("username")
        return "reCAPTCHA validé ! Bienvenue"
    else:
        return "reCAPTCHA invalide - veuillez réessayer."


if __name__ == "__main__":
    app.run(debug=True)
