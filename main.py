from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def sumar_numeros():
    resultado = None
    numero1 = ""
    numero2 = ""
    
    if request.method == 'POST':
        try:
            numero1 = request.form['numero1']
            numero2 = request.form['numero2']
            
            # Convertir a float para manejar números decimales
            num1 = float(numero1)
            num2 = float(numero2)
            
            # Realizar la suma
            resultado = num1 + num2
            
        except ValueError:
            resultado = "Error: Ingresa números válidos"
        except Exception as e:
            resultado = f"Error: {str(e)}"
    
    return render_template('index.html', 
                         resultado=resultado,
                         numero1=numero1,
                         numero2=numero2)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
