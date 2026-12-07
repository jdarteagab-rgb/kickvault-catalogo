from pathlib import Path
from flask import Flask, render_template, jsonify
from productos import productos

app = Flask(__name__)

@app.route("/")
def inicio():
    tiene_logo = (Path(app.static_folder) / "img" / "logo.png").is_file()
    return render_template("index.html", productos=productos, tiene_logo=tiene_logo)

@app.route("/producto/<int:id>")
def producto(id):
    producto_encontrado = next(
        (p for p in productos if p["id"] == id),
        None
    )
    
    if producto_encontrado is None:
        return "Producto no encontrado", 404
    
    relacionados = [
        p for p in productos
        if p["marca"] == producto_encontrado["marca"] and p["id"] != producto_encontrado["id"]
    ][:4]
    
    return render_template(
        "producto.html",
        producto=producto_encontrado,
        relacionados=relacionados
    )

@app.route("/api/productos")
def api_productos():
    return jsonify(productos)

@app.route("/api/productos/<int:id>")
def api_producto(id):
    producto_encontrado = next(
        (p for p in productos if p["id"] == id),
        None
    )
    
    if producto_encontrado is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    
    return jsonify(producto_encontrado)

if __name__ == "__main__":
    app.run(debug=True)