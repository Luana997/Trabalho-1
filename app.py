from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'imc_secret_key_2026'


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/resultados')
def resultados():
    calculos = [
        {
            'nome': 'Ana Paula', 
            'peso': 39.4,
            'altura': 1.58,
            'imc': round(39.4 / (1.58 ** 2), 2),
            'classificacao':  'Peso normal'
        },
        {
            'nome': 'Carlos Oliveira Lima', 
            'peso': 95.0,
            'altura': 1.78,
            'imc': round(95.0 / (1.78 ** 2), 2),
            'classificacao':  'Sobrepeso'
        },
         {
            'nome': 'Fernanda de Almeida Santos', 
            'peso': 112.0,
            'altura': 1.70,
            'imc': round(112.0 / (1.70 ** 2), 2),
            'classificacao':  'Obesidade grau I'
        },
         {
            'nome': 'Roberto Silva', 
            'peso': 120.0,
            'altura': 1.65,
            'imc': round(120.0 / (1.65 ** 2), 2),
            'classificacao':  'Obesidade grau II'
        },
    ]
    return render_template('resultados.html', calculos=calculos, total=len(calculos))


@app.route('/calcular', methods=['GET', 'POST'])
def calcular():

    if request.method =='POST':
        nome = request.form.get('nome', 'Não achei porcaria nenhuma')
        peso = request.form.get('peso', 'Não achei porcaria nenhuma')
        altura = request.form.get('altura', 'Não achei porcaria nenhuma')

        imc = round(float(peso) / (float(altura) **2),2)
        
        if imc < 18.5:
            classificacao = 'Abaixo do peso'

        elif imc < 25:
            classificacao = 'Peso normal'

        elif imc < 30:
            classificacao = 'Sobrepeso'

        elif imc < 35:
            classificacao = 'Obesidade grau I'

        elif imc < 40:
            classificacao = 'Obesidade grau II'

        elif imc >= 40:
            classificacao = 'Obesidade grau III'

        else:
            classificacao = 'Deu erro na conta!'

        flash(f'IMC: {imc} - Classificação: {classificacao}', 'success')



        return redirect(url_for('resultados'))



    return render_template('formulario.html')



if __name__ == '__main__':
    app.run(debug=True)
