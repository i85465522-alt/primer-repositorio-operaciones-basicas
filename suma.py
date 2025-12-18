from flask import flask, render_template, request


app = flask(__name__)

@app.router('/', methods=['GET', 'POST',])
def suma():
    num1 = request.form.get('num1','0')
    num2 = request.form.get('num2','0')
    
    num3 = request.form.get('num3','0')

    resultado = int(num1) + int(num2) + int(num3)
    return render_template('suma.html', resultado = resultado)
if __name__== '__main__':
    app.run()


