from flask import Flask, jsonify, render_template

from productos import TALLAS_36_44, productos


app = Flask(__name__)


def buscar_producto(id):
    return next((par for par in productos if par["id"] == id), None)


@app.route("/")
def inicio():
    return render_template("index.html", productos=productos)


@app.route("/producto/<int:id>")
def producto(id):
    par = buscar_producto(id)

    if par is None:
        return "Producto no encontrado", 404

    # Cuando el inventario está por confirmar, el cliente puede elegir
    # la talla que quiere consultar por WhatsApp.
    ficha = par
    if par["tallas"] is None:
        ficha = {**par, "tallas": TALLAS_36_44}

    relacionados = [
        otro
        for otro in productos
        if otro["marca"] == par["marca"] and otro["id"] != par["id"]
    ][:4]

    return render_template(
        "producto.html",
        producto=ficha,
        relacionados=relacionados,
    )


@app.route("/api/productos")
def api_productos():
    return jsonify(productos)


@app.route("/api/productos/<int:id>")
def api_producto(id):
    par = buscar_producto(id)

    if par is None:
        return jsonify({"error": "Producto no encontrado"}), 404

    return jsonify(par)


if __name__ == "__main__":
    app.run(debug=True)
