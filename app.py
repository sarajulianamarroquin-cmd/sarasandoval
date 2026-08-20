from flask import Flask, redirect, render_template, request
import mysql.connector


app = Flask(__name__)


def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="sarajp",
        password="123456789",
        database="gala_atelier"
    )


# =====================================================
# PÁGINA PRINCIPAL
# =====================================================

@app.route("/")
def inicio():

    return render_template("index.htm")


# =====================================================
# CONTACTO
# =====================================================

@app.route("/tienda")
def tienda():

    return redirect("/contacto")


@app.route("/contacto", methods=["GET", "POST"])
def contacto():

    if request.method == "POST":
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO contactos (nombre, correo, asunto, mensaje)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    request.form["nombre"],
                    request.form["correo"],
                    request.form["asunto"],
                    request.form["mensaje"]
                )
            )
            conexion.commit()
        finally:
            cursor.close()
            conexion.close()

        return redirect("/contacto?enviado=1")

    return render_template("contacto.htm")


# =====================================================
# EJECUTAR
# =====================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )