
from flask import Flask, render_template, url_for, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("inicio.html")


@app.route("/mantenedor")
def mantenedor():
    return render_template("mantenedor.html")


@app.route("/comprador")
def comprador():
    return render_template("comprador.html")


@app.route("/consulta")
def consulta():
    return render_template("consulta.html")


@app.route("/prueba", methods=["GET", "POST"])
def prueba():

    mensaje = ""

    if request.method == "POST":

        nombre = request.form["nombre"]

        mensaje = "Producto recibido por el servidor: " + nombre

    return render_template("prueba.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run()
