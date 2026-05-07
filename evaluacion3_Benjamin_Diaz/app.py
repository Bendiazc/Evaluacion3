from flask import Flask, render_template, request
app = Flask(__name__)
@app.route('/')
def index() :
    return render_template('index.html')

@app.route('/nombres', methods=['GET','POST'])
def nombre():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres = [nombre1, nombre2, nombre3]
        mas_largo = max(nombres, key=len)
        cantidad = len(mas_largo)
        return render_template('nombres.html', var=mas_largo, cantidad=cantidad)
    return render_template('nombres.html')

@app.route('/notas', methods=['GET','POST'])
def notas():
    if request.method == 'POST':
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])

        if nota1 > 70 or nota2 > 70 or nota3 > 70:
            return "Valor no permitido"

        if asistencia > 100:
            return "Valor no permitido"

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 40 and asistencia >= 75:
            resultado = f"{promedio}<br>APROBADO"
        else:
            resultado = f"{promedio}<br>REPROBADO"

        return render_template('notas.html', resultado=resultado)
    return render_template('notas.html')

if __name__ == '__main__':
    app.run(debug= True)

