from flask import Flask, jsonify, render_template

from productos import productos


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

    relacionados = [
        otro for otro in productos
        if otro["marca"] == par["marca"] and otro["id"] != par["id"]
    ][:4]

    return render_template(
        "producto.html",
        producto=par,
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
