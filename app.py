import os

from flask import Flask, redirect, render_template, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "chave-secreta-do-gustavo_dev")  # Obrigatória para usar session no Flask

PRODUTOS = [
    {
        "id": 1,
        "nome": "Comunicação Visual",
        "preco": 150.00,
        "imagem": "img/windbanner.jpg",
        "alt": "comunicacao",
    },
    {
        "id": 2,
        "nome": "Mídias Sociais",
        "preco": 120.00,
        "imagem": "folio/midia.jpg",
        "alt": "midias",
    },
    {
        "id": 3,
        "nome": "Caricaturas",
        "preco": 90.00,
        "imagem": "folio/caricatura.jpg",
        "alt": "Caricaturas",
    },
]


@app.route("/")
def index():
  carrinho = session.get("carrinho", [])
  total = sum(item["preco"] for item in carrinho)
  return render_template(
      "index.html", produtos=PRODUTOS, carrinho=carrinho, total=total
  )


@app.route("/adicionar/<int:produto_id>", methods=["POST"])
def adicionar_ao_carrinho(produto_id):
  produto = next((p for p in PRODUTOS if p["id"] == produto_id), None)

  if produto:
    carrinho = session.get("carrinho", [])
    carrinho.append({
        "id": produto["id"],
        "nome": produto["nome"],
        "preco": produto["preco"],
        "imagem": produto["imagem"],
    })
    session["carrinho"] = carrinho

  return redirect(url_for("index"))
@app.route("/limpar", methods=["POST"])
def limpar_carrinho():
  session.pop("carrinho", None)
  return redirect(url_for("index"))
@app.route("/finalizar", methods=["POST"])
def finalizar_compra():
    carrinho = session.get("carrinho", [])
    if not(carrinho):
        return redirect(url_for("index"))
    total = sum(item["preco"] for item in carrinho)
    session["carrinho"] = []
    return render_template("pagamento.html", total=total, itens=carrinho,)

if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port,debug=False )