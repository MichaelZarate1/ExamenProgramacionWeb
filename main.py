from flask import Flask, render_template, request

VALOR_PINTURA = 9000

USUARIOS_REGISTRADOS = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"}
}

app = Flask(__name__)
app.debug = True


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    total_sin_descuento = None
    descuento_aplicado = None
    total_a_pagar = None

    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            cantidad = int(request.form['cantidad'])

            total_sin_descuento = cantidad * VALOR_PINTURA

            tasa_descuento = 0.0

            if edad < 18:
                tasa_descuento = 0.0
            elif 18 <= edad <= 30:
                tasa_descuento = 0.15
            elif edad > 30:
                tasa_descuento = 0.25

            monto_descuento = total_sin_descuento * tasa_descuento
            total_a_pagar = total_sin_descuento - monto_descuento

            descuento_aplicado = monto_descuento

        except ValueError:
            nombre = "Error"
            total_sin_descuento = "Valores numéricos no válidos."
            descuento_aplicado = 0.0
            total_a_pagar = 0.0

    return render_template('ejercicio1.html',
                           nombre=nombre,
                           total_sin_descuento=total_sin_descuento,
                           descuento_aplicado=descuento_aplicado,
                           total_a_pagar=total_a_pagar)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje_sesion = None

    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario in USUARIOS_REGISTRADOS:
            datos_usuario = USUARIOS_REGISTRADOS[usuario]

            if datos_usuario['password'] == contrasena:
                rol = datos_usuario['rol']
                mensaje_sesion = f"Bienvenido {rol} {usuario}"
            else:
                mensaje_sesion = "Usuario o contraseña incorrectos"
        else:
            mensaje_sesion = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html',
                           mensaje_sesion=mensaje_sesion)


if __name__ == '__main__':
    app.run()