from datetime import datetime
from flask import Flask, render_template

#carrega as fucionalidade do flask na variavel app.
app= Flask(__name__)

#atualziar data do roda pe das paginas
@app.context_processor
def atualizar_data():
    return {"anoAtual": datetime.now().year }

# carrega a pagina index.html
@app.route("/")
def index():
    return render_template("index.html")

# carrega a pagina sobre.html
@app.route("/sobre")
def sobre():
    return render_template("sobre.html")
    
@app.route("/produto")
def produto():
    return render_template("produto.html")



if __name__ == "__main__":
    app.run(debug=True)
