#instalar progama no terminal
#pip install flask

from flask import Flask, render_template

app= Flask(__name__)
# funçao para chamar o auivo principal(index.html)
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sobre")
def sobre():
    # carrega a pagina sobre html
    return render_template("sobre.html")


@app.route("/servico")
def servico():
    return render_template("servico.html")
# funçao para executar o arquivo(app.py)
if __name__=="__main__":
    app.run(debug=True)
